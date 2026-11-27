from os import getenv

DEVELOPMENT_DB = {
    'server': 'abcdev-mx.database.windows.net',
    'user': 'mx-admin',
    'database': 'abc_country_mart_mx',
    'password': getenv('MSSQL_PASS')
}

PRODUCTION_DBS = {
    'SEMANTICS': {
        'server': 'abcpro-central.database.windows.net',
        'user': getenv('MSSQL_USER'),
        'database': 'abc_pro_semantics',
        'password': getenv('MSSQL_PASS')
    },
    'AE': {
        'server': 'abcpro-ae.database.windows.net',
        'user': getenv('MSSQL_USER'),
        'database': 'abc_pro_country_mart_ae',
        'password': getenv('MSSQL_PASS')
    },
    'AR': {
        'server': 'abcpro-ar.database.windows.net',
        'user': getenv('MSSQL_USER'),
        'database': 'abc_pro_country_mart_ar',
        'password': getenv('MSSQL_PASS')
    },
    'CL': {
        'server': 'abcpro-cl.database.windows.net',
        'user': getenv('MSSQL_USER'),
        'database': 'abc_pro_country_mart_cl',
        'password': getenv('MSSQL_PASS')
    },
    'CO': {
        'server': 'abcpro-co.database.windows.net',
        'user': getenv('MSSQL_USER'),
        'database': 'abc_pro_country_mart_co',
        'password': getenv('MSSQL_PASS')
    },
    'ID': {
        'server': 'abcpro-id.database.windows.net',
        'user': getenv('MSSQL_USER'),
        'database': 'abc_pro_country_mart_id',
        'password': getenv('MSSQL_PASS')
    },
    'IN': {
        'server': 'abcpro-in.database.windows.net',
        'user': getenv('MSSQL_USER'),
        'database': 'abc_pro_country_mart_in',
        'password': getenv('MSSQL_PASS')
    },
    'MX': {
        'server': 'abcpro-mx.database.windows.net',
        'user': getenv('MSSQL_USER'),
        'database': 'abc_pro_country_mart_mx',
        'password': getenv('MSSQL_PASS')
    },
    'NG': {
        'server': 'abcpro-ng.database.windows.net',
        'user': getenv('MSSQL_USER'),
        'database': 'abc_pro_country_mart_ng',
        'password': getenv('MSSQL_PASS')
    },
    'PK': {
        'server': 'abcpro-pk.database.windows.net',
        'user': getenv('MSSQL_USER'),
        'database': 'abc_pro_country_mart_pk',
        'password': getenv('MSSQL_PASS')
    }
}
