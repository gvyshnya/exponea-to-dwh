#!/usr/bin/env python3
# external modules
from datetime import datetime, timedelta
from typing import List, Dict

# application specific modules
from utils.mssql_connector import connect_db, disconnect_db
from utils.email_report_queries import create_entry, join_entry
from utils.exponea_api import fetch_report_csv
from utils.utils import clean_row_data, escape_special_characters, get_data_dict
from config.exponea import EMAIL_RAW_DATA_REPORTS, ATTRIBUTED_BOOKINGS_REPORTS
from config.db import DEVELOPMENT_DB

VALID_COUNTRIES = ['AE', 'AR', 'CL', 'CO', 'GL', 'IN', 'ID', 'MX','NG', 'PK', 'PL', 'DV']

# last time_frame days are considered for import (excluding today)
def export_controller(mode: str = 'yesterday',
                      db: Dict[str, str] = DEVELOPMENT_DB,
                      enabled_countries: List[str] = VALID_COUNTRIES) -> bool:
    """
    Exports Exponea Data to the selected DB.
    The table must exist in the DB before running.
    :param mode: Possible values: `lifetime` or `yesterday`.
    :param db: The DB parameters from the `config.db` package.
    :param enabled_countries: The countries to run.
    :return: `True` if everything was OK.
    """
    # connect to db
    db_connection = connect_db(db)
    for country in enabled_countries:
        print('enabled_countries', enabled_countries)
        if country not in EMAIL_RAW_DATA_REPORTS:
            raise Exception('no report for country {}.'.format(country))
        else:
            for project in EMAIL_RAW_DATA_REPORTS[country]:
                print('Running for project: {}'.format(project))
                # fetch raw data report
                csv = fetch_report_csv(project, EMAIL_RAW_DATA_REPORTS[country][project])
                # create entries in DB
                print('create email data entries for {}'.format(project))
                # get_data dict that consolidates campaigns where name was changed,
                # based on entry hash
                data_dict = get_data_dict(csv, project, country)
                for entry_hash in data_dict:
                    row_data = data_dict[entry_hash]
                    today_date = datetime.utcnow().date()
                    if mode == 'lifetime':
                        run = True if row_data['timestamp'] != today_date else False
                    elif mode == 'yesterday':
                        time_to_consider = today_date - timedelta(days=1)
                        run = True if row_data['timestamp'] >= time_to_consider and row_data['timestamp'] != today_date else False
                    if run:
                        # clean the row data
                        cleaned_row_data = clean_row_data(row_data)
                        escaped_row_data = escape_special_characters(cleaned_row_data)
                        ## remove new lines
                        create_entry(escaped_row_data, db_connection['cursor'], country)
                    else:
                        continue
                # check whether attributed bookings is there for project country configuration
                try:
                    report_id = ATTRIBUTED_BOOKINGS_REPORTS[country][project]
                except KeyError:
                    pass
                else:
                    # fetch attributed bookings report
                    print('inserting attributed bookings for {}'.format(project))
                    csv = fetch_report_csv(project, report_id)
                    for row in csv[1:]:
                        row_data = {
                            'campaign_id': row[0],
                            'action_id': row[1],
                            'timestamp': datetime.utcfromtimestamp(int(row[3])).date(),
                            'attributed_bookings': row[4]
                        }
                        if mode == 'lifetime':
                            run = True if row_data['timestamp'] != today_date else False
                        elif mode == 'yesterday':
                            time_to_consider = today_date - timedelta(days=1)
                            run = True if row_data['timestamp'] >= time_to_consider and row_data['timestamp'] != today_date else False
                        if run:
                            join_entry(row_data, db_connection['cursor'])

                # commit connection after data for single project was imported
                db_connection['connection'].commit()
                print('export successful for {}'.format(project))
                print('#'*70)

    # close connection to DB
    disconnect_db(db_connection['connection'], db_connection['cursor'])

    return True
