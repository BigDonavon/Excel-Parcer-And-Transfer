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


def parse_and_sort_excel(input_file, keyword, search_column, sort_column):
    # this line df = dataframe(2d vector) and makes a pandas(pd).read_excel_file() function
    df = pd.read_excel(input_file)

    # This will find the rows where the keyword exist
    parser = df[df[search_column].str.contains(keyword, case=False, na=False)]

    # This will sort using the parameter sort_column which will be a user selected column for dynamically
    # sorting so its not hardcoded names of whatever they sort
    sorted_dataframe = parser.sort_values(by=sort_column)

    return sorted_dataframe
