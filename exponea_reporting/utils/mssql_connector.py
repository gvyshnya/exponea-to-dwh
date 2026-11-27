# import pymssql
import pyodbc

# MX read only
def connect_db(db):
    # connection = pymssql.connect(db['server'], db['user']+'@'+db['server'], db['password'], db['database'])
    connection = pyodbc.connect(driver='ODBC Driver 17 for SQL Server', server=db['server'], database=db['database'], uid=db['user'], pwd=db['password'])
    cursor = connection.cursor()
    return {
        'cursor': cursor,
        'connection': connection
        }

def disconnect_db(connection, cursor):
    cursor.close()
    connection.close()
    print('MS SQL connection is closed')
    return None
