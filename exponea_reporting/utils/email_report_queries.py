from datetime import datetime, timezone
from config.logger import get_logger

def create_entry(row_data, cursor, country):
    logger = get_logger('email_report_queries.create_entry')
    query = '''
        IF NOT EXISTS (SELECT * FROM ExponeaEmail WHERE id = '{id}')
        INSERT INTO ExponeaEmail (
            id,
            action_name,
            country,
            action_id,
            campaign_name,
            campaign_id,
            day,
            enqueued,
            delivered,
            complained,
            unsubscribed,
            bounced,
            opened,
            clicked,
            project)
            VALUES (
            '{id}',
            '{action_name}',
            '{country}',
            '{action_id}',
            '{campaign_name}',
            '{campaign_id}',
            '{timestamp}',
            '{volume_enqueued}',
            '{volume_delivered}',
            '{complained}',
            '{unsubscribed}',
            '{bounced}',
            '{volume_opened}',
            '{volume_clicked}',
            '{project}')
            '''.format_map(row_data)
    cursor.execute(query)
    return None

# merge attributed bookings into the table based on campaign/action id and timestamp
def join_entry(row_data, cursor):
    cursor.execute('''
        UPDATE ExponeaEmail
        SET attributed_bookings = '{attributed_bookings}'
        WHERE action_id = '{action_id}'
            AND campaign_id = '{campaign_id}'
            AND day = '{timestamp}'
        '''.format_map(row_data))
    return None
