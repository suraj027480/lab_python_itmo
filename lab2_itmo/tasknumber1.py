import pandas as pd

# Load the dataset 'books.csv' using a semicolon delimiter
df = pd.read_csv('books.csv', delimiter=';')

# The column containing the book title is 'Название' (Title)
title_column = 'Название'

# Calculate the length of the title string for each record
# .astype(str) handles any non-string values (like NaNs) by converting them to string
title_lengths = df[title_column].astype(str).str.len()

# Count the number of records where the title length is greater than 30
count_long_titles = (title_lengths > 30).sum()

# Print the result
print(f"Number of records where the Title string is longer than 30 characters: {count_long_titles}")

"""This code outputs:
Number of records where the Title string is longer than 30 characters: 2933"""