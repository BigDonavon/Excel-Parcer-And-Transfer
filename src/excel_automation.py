import pandas as pd

# this will open the file and then take the column names and return them for a dropdown selection
# to use for sorting function


def get_excel_headers(input_file):
    df = pd.read_excel(input_file, nrows=0)
    return list(df.columns)


"""
This is the code for parsing through the file and sorting it in alphabetical order
input_file takes the users file and reads from it
keyword will take the string keyword that was inputed in GUI
and then parse the excel sheet for it
"""


def parse(input_file, keyword, search_column):
    # this line df = dataframe(2d vector) and makes a pandas(pd).read_excel_file() function
    df = pd.read_excel(input_file)

    # This will find the rows where the keyword exist
    parser = df[df[search_column].str.contains(
        keyword, case=False, na=False)].copy()


# nrows starts from 0-n and is saying "I'll read n rows total" instead of reading 5 or whatever aka "Number of Rows"
# This is the function for getting the headers so the user can select which header they would like to parse through
def get_header(file_path, header_row_index=0):
    try:
        # makes a data frame of the headers selected
        df = pd.read_excel(file_path, header=header_row_index, nrows=0)
        # returns a list of df.columns (vector in c++ where as a dict is equivalent to map)
        return list(df.columns)
    except Exception as e:
        # no file or row has index out of bounds
        print(f"Error reading headers: {e}")
        return []


def date_to_age(parsed_df):
