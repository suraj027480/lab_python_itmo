import pandas as pd
import numpy as np
import io

# Load the dataset
df = pd.read_csv('books.csv', delimiter=';')

# Convert 'Дата поступления' to datetime and extract the year.
df['Дата поступления'] = pd.to_datetime(df['Дата поступления'], errors='coerce')
df['Год'] = df['Дата поступления'].dt.year.astype('Int64')

# Drop records where critical fields are missing
df_clean = df.dropna(subset=['Автор', 'Название', 'Год']).copy()

NUM_RECORDS = 20

# Choose 20 records arbitrarily (randomly)
np.random.seed(42) # Set seed for reproducibility
records_to_sample = min(NUM_RECORDS, len(df_clean))
arbitrary_records = df_clean.sample(n=records_to_sample, random_state=42)

# Generate the bibliographic references: <author>. <title> - <year>
references = []
for index, row in arbitrary_records.iterrows():
    # Get the year as a string without '.0' if it were float
    year_str = str(row['Год'])
    reference = f"{row['Автор']}. {row['Название']} - {year_str}"
    references.append(reference)

# Format content with line numbering
file_content = ""
for i, ref in enumerate(references):
    file_content += f"{i+1}. {ref}\n"

# The content was saved to 'bibliographic_references.txt'