import logging.config
from logging import Logger

def get_logger(logger_name: str) -> Logger:
    logging_config = {
        'version': 1,
        'disable_existing_loggers': True,
        'handlers': {
            'console': {
                'class': 'logging.StreamHandler',
                'formatter': 'consoleFormatter',
                'level': 'DEBUG'
            }
        },
        'formatters': {
            'jsonFormatter': {
                'format': '{ '
                          '"loggerName":"%(name)s", '
                          '"asciiTime":"%(asctime)s", '
                          '"fileName":"%(filename)s", '
                          '"logRecordCreationTime":"%(created)f", '
                          '"functionName":"%(funcName)s", '
                          '"levelNo":"%(levelno)s", '
                          '"lineNo":"%(lineno)d", '
                          '"time":"%(msecs)d", '
                          '"levelName":"%(levelname)s", '
                          '"message":"%(message)s" '
                          '}'
            },
            'consoleFormatter': {
                'format': '%(asctime)s %(levelname)s %(name)s: %(message)s'
            }
        },
        'loggers': {
            '': {
                'handlers': ['console'],
                'level': 'DEBUG'
            }
        }
    }
    logging.config.dictConfig(logging_config)

    return logging.getLogger(logger_name)
