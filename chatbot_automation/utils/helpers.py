import pandas as pd
import os

def load_test_data_from_csv(file_path):
    """
    Loads test data from a CSV file into a pandas DataFrame.
    This is a crucial utility for our data-driven testing approach.

    :param file_path: The relative or absolute path to the CSV file.
    :return: A pandas DataFrame containing the test data.
    :raises FileNotFoundError: If the file at the specified path does not exist.
    :raises IOError: If there is an error reading the file (e.g., it's not a valid CSV).
    """
    # We first check if the file exists to provide a clear error message.
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"The data file was not found at the path: {file_path}")

    # We use a try-except block to handle potential errors during CSV parsing.
    try:
        # pandas.read_csv is a powerful function to read structured data.
        df = pd.read_csv(file_path)
        # It's good practice to log how many records were loaded.
        print(f"Successfully loaded {len(df)} test cases from {os.path.basename(file_path)}.")
        return df
    except Exception as e:
        # If pandas fails to read the file (e.g., malformed CSV), we raise an error.
        raise IOError(f"An error occurred while reading the CSV file '{file_path}': {e}")
