import pandas as pd

# Load the dataset using a semicolon delimiter
df_en = pd.read_csv('books-en.csv', delimiter=';')

# --- 1. List of all Publishers without repetitions ---
# Extract unique publishers and sort them for presentation
unique_publishers = df_en['Publisher'].unique().tolist()
unique_publishers.sort()


# --- 2. The 20 most popular books ---
# Group by unique book identifier (Title and Author) 
popular_books = df_en.groupby(['Book-Title', 'Book-Author']).agg(
    Total_Downloads=('Downloads', 'sum'),
    Publisher=('Publisher', 'first') # Keep one publisher entry for display
).reset_index()

# Sort by 'Total_Downloads' in descending order
popular_books = popular_books.sort_values(by='Total_Downloads', ascending=False)

# Select the top 20 records
top_20_popular_books = popular_books.head(20)

# Format the results for clean display
top_20_output = top_20_popular_books[['Book-Title', 'Book-Author', 'Publisher', 'Total_Downloads']].rename(
    columns={'Total_Downloads': 'Downloads'}
)

# Print the results for verification and display
print("\n--- List of Unique Publishers (Total Count and First 10) ---")
print(f"Total Unique Publishers: {len(unique_publishers)}")
print(unique_publishers[:10])
print(f"... and {len(unique_publishers) - 10} more.")


print("\n--- The 20 Most Popular Books (by Total Downloads) ---")
print(top_20_output.to_markdown(index=False))