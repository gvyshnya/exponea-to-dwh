import argparse
import traceback
from config.logger import get_logger
from exporter import VALID_COUNTRIES, export_controller
from config.db import PRODUCTION_DBS, DEVELOPMENT_DB

def get_args(raw_arguments: str = None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--full-reload', dest='full_reload', action='store_true', default=False,
                        help='Reload ALL the data.')
    parser.add_argument('--country', dest='country', action='store', choices=VALID_COUNTRIES.append('ALL'),
                        help='The country to upload (Only one to be specified). ALL to sync the data from all coutries!')
    parser.add_argument('--test', dest='test', action='store_true', default=False,
                        help='Indicates that this should be a test run and that test DB is use')

    return parser.parse_args(raw_arguments)


def launch_export_job(args):
    logger = get_logger('laucher.launch_export_job')

    try:
        logger.info('Starting with the following parameters: {args}'.format(args=args))
        mode = 'lifetime' if args.full_reload else 'yesterday'
        if args.test:
            db = DEVELOPMENT_DB
        else:
            if args.country in ['ALL', None]:
                db = PRODUCTION_DBS['SEMANTICS']
            else:
                db = PRODUCTION_DBS[args.country]
        if args.country in ['ALL', None]:
            VALID_COUNTRIES.remove('ALL')
            country_list = VALID_COUNTRIES
        else:
            country_list = [args.country]

        all_went_well = export_controller(mode=mode, db=db, enabled_countries=country_list)

        if all_went_well:
            logger.info('SUCCESS!')
        else:
            logger.error('Weird status, please check.')
    except:
        logger.critical('Critical exception caught {}'.format(traceback.format_exc()))
        raise
