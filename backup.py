"""A script to back up a specified folder to a destination directory daily at a specified time."""

import os
import shutil
import datetime
import schedule
import time

# Define source and destination directories
source_dir = '/Users/abc/Downloads/PPSC Application'
destination_dir = '/Users/abc/Downloads/backup'

# Function to copy folder
def copy_folder_to_directory(source, dest):
    today = datetime.date.today()
    dest_dir = os.path.join(dest, str(today))

    try:
        # Create destination directory if it doesn't exist
        shutil.copytree(source, dest_dir)
        print(f'Folder copied to {dest_dir}')
    except FileExistsError:
        print(f'Backup for today already exists at {dest_dir}')

# Schedule the backup task daily at a specified time
schedule.every().day.at('19:49').do(lambda: copy_folder_to_directory(source_dir,destination_dir))

# Keep the script running
while True:
    schedule.run_pending() # Check for scheduled tasks
    time.sleep(60) # Sleep for a minute