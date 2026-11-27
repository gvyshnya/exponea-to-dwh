import mysql.connector
from mysql.connector import Error

def connect_db():
  try:
    connection = mysql.connector.connect(host='localhost',
                               database='email_data',
                               user='root',
                               password='')
    if connection.is_connected():
             db_Info = connection.get_server_info()
             print('Connected to MySQL database... MySQL Server version on ', db_Info)
             cursor = connection.cursor()
  except Error as e :
      print ('Error while connecting to MySQL', e)

  return {
    'cursor': cursor,
    'connection': connection
  }

def disconnect_db(connection, cursor):
  if(connection.is_connected()):
      cursor.close()
      connection.close()
      print('MySQL connection is closed')

  return None

def create_db(cursor):
  cursor.execute('''CREATE TABLE IF NOT EXISTS email(
       action_name VARCHAR(255) NOT NULL,
       country VARCHAR(2) NOT NULL,
       action_id VARCHAR(40) NOT NULL,
       campaign_name VARCHAR(255) NOT NULL,
       campaign_id VARCHAR(40) NOT NULL,
       day TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
       enqueued INT NOT NULL,
       delivered INT NOT NULL,
       complained INT NOT NULL,
       unsubscribed INT NOT NULL,
       bounced INT NOT NULL,
       opened INT NOT NULL,
       clicked INT NOT NULL,
       attributed_bookings INT DEFAULT 0
        );''')

  return None
