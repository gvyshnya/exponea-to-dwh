import re
import hashlib
from datetime import datetime

# columns that need to be cleaned:
TEXT_COLUMNS = ['action_name','campaign_name']

# metrics that should be consolidated in case of name change in campaign
METRICS = [
    'volume_enqueued',
    'volume_delivered',
    'complained',
    'unsubscribed',
    'bounced',
    'volume_opened',
    'volume_clicked',
]

def clean_row_data(row_data):
    # new line elements
    unwanted_characters = re.compile("[\n]")
    for column in TEXT_COLUMNS:
        to_clean = row_data[column]
        # substitute unwanted characters
        row_data[column] = unwanted_characters.sub('', to_clean)
    return row_data

def escape_special_characters(row_data):
    for column in TEXT_COLUMNS:
        word_to_escape = row_data[column]
        # escape single quote using 2 single quotes
        row_data[column] = word_to_escape.replace("'", "''")
    return row_data

# this method generates a md5 hash based on the Day, action_id and campaign_id
def get_entry_hash(project, campaign_id, action_id, timestamp):
    string_to_hash = '{}-{}-{}-{}'.format(project, campaign_id, action_id, timestamp)
    # string needs to be binary encoded
    hash_object = hashlib.md5(string_to_hash.encode('utf-8'))
    return hash_object.hexdigest()

def get_data_dict(csv, project, country):
    data_dict = {}
    for row in csv[1:]:
        timestamp = datetime.utcfromtimestamp(int(row[4])).date()
        row_data = {
            'action_name': row[0],
            'country': country,
            'campaign_name': row[2],
            'volume_enqueued': row[5],
            'volume_delivered': row[6],
            'complained': row[7],
            'unsubscribed': row[8],
            'bounced': row[9],
            'volume_opened': row[10],
            'volume_clicked': row[11],
            'project': project,
            'timestamp': timestamp,
            'campaign_id': row[3],
            'action_id': row[1],
        }
        row_id = get_entry_hash(row_data['project'], row_data['campaign_id'], row_data['action_id'], row_data['timestamp'])
        # check whether row_id is already present:
        if row_id in data_dict:
            # update metrics
            updated_row_data = get_aggregated_data_dict(data_dict[row_id], row_data)
            data_dict[row_id].update(updated_row_data)
        else:
            data_dict[row_id] = {'id': row_id}
            data_dict[row_id].update(row_data)
    return data_dict

def get_aggregated_data_dict(data_dict, row_data):
    for metric in METRICS:
        data_dict[metric] = int(data_dict[metric]) + int(row_data[metric])
    return data_dict







