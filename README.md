
# Exponea to DWH

This repo contains scripts for exporting data from Exponea to the DWH.
Currently, only email campaign data is exported.


## Setup

- Download python 3.x

### Usage

The import script can be started by calling the function `export_controller.py` from the `main.py` file in the root of the repo.

Following parameters can be passed for configuring the import:

1/ `mode` (default=yesterday): Can be 'yesterday' or 'lifetime'

- If yesterday is selected only data of the previous day will be exported.
- If lifetime is selected all available data on Exponea will be exported.

2/ `db` (default=DEVELOPMENT_DB): This parameter is an object containing values for server, user, database and password

- This parameter specifies the Database the data should be exported to.
- Note: The script does not automatically create the table. The table can be created using the SQL query from create_table.sql.

3/ `enabled_countries`: This parameter is a list containing the country codes for the script to run for

- Note: 'DV' stands for Development. For this "country", email data from the Development project within Exponea will be exported to DWH.








