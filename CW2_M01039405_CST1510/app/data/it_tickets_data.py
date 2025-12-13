import pandas as pd
import os
import sys

# define path to find the csv file.
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, '..', '..'))


def load_it_tickets_data():
    # load the it_tickets.csv file

    try:
        # construct path to go from project root down into the 'DATA' folder
        file_path = os.path.join(PROJECT_ROOT, 'DATA', 'it_tickets.csv')
        df = pd.read_csv(
            file_path,
            parse_dates=['created_at']  # only parse the creation date column
        )

        # resolution duration is provided in hours in the csv.
        df['resolution_duration'] = df['resolution_time_hours']

        # rename columns for simpler access and use.
        df.columns = ['ticket_id', 'priority', 'description', 'status', 'staff_member', 'submission_date',
                      'resolution_time_hours', 'resolution_duration']

        # select the required columns for service use.
        return df[['ticket_id', 'staff_member', 'submission_date', 'resolution_duration', 'status', 'priority']]

    except FileNotFoundError:
        # return none if the file is not found.
        return None