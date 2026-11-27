import csv
import json
import base64
import requests
from config.exponea import SECRET_KEYS, PUBLIC_KEYS, PROJECT_TOKENS
from config.exponea_errors import EXPONEA_ERRORS

HOST = 'https://abc-api.exponea.com/data/v2/projects/'

# performs API request to analyses/report endpoint
def exponea_request(project, method='POST', payload={}, endpoint='/analyses/report'):
    print('project token', PROJECT_TOKENS[project] )
    url = ''.join([
        HOST,
        PROJECT_TOKENS[project],
        endpoint
    ])
    authorization = get_basic_token(project)
    headers = {
        'Authorization': 'Basic {}'.format(authorization),
        'Content-Type': 'application/json',
        'cache-control': 'no-cache'
    }

    return requests.request(method, url, data=json.dumps(payload), headers=headers)

def get_basic_token(project):
    print('public key', PUBLIC_KEYS[project])
    print('private key', SECRET_KEYS[project])
    concatenated_keys = '{0}:{1}'.format(PUBLIC_KEYS[project], SECRET_KEYS[project]).encode('utf-8')

    return base64.b64encode(concatenated_keys).decode('utf-8')

def fetch_report_csv(project, analysis_id):
    payload = {
        'analysis_id': analysis_id,
        'timezone': 'UTC',
        'format': 'csv'
    }
    response = exponea_request(project, method='POST', payload=payload, endpoint='/analyses/report')
    print('Status code --> ' + str(response.status_code))
    if response.status_code != 200:
        if response.status_code not in EXPONEA_ERRORS:
            raise Exception('Error for status code {} not known'.format(response.status_code))
        else:
            raise Exception(EXPONEA_ERRORS[response.status_code])
    response = response.text
    parsed_csv = csv.reader(response.splitlines(), delimiter=',')
    data_rows = list(parsed_csv)

    return data_rows
