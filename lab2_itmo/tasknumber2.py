import pandas as pd

# Load the dataset
df = pd.read_csv('books.csv', delimiter=';')

# Define the year limit
YEAR_LIMIT = 2016

def search_books_by_author_and_year(df, author_name, max_year):
 
    # 1. Convert 'Дата поступления' to datetime objects.
    df['Дата поступления'] = pd.to_datetime(df['Дата поступления'], errors='coerce')

    # 2. Filter by year: acquisition date must be on or before Dec 31st of the max_year.
    date_limit = pd.to_datetime(f'{max_year}-12-31')
    year_filter = df['Дата поступления'] <= date_limit

    # 3. Filter by author (case-insensitive)
    author_filter = df['Автор'].str.contains(author_name, case=False, na=False)

    # 4. Combine both filters
    filtered_df = df[year_filter & author_filter].copy()

    # 5. Select, rename, sort, and drop duplicates for clean results
    result_columns = {
        'Название': 'Title',
        'Автор': 'Author',
        'Дата поступления': 'Acquisition Date'
    }
    result = filtered_df[list(result_columns.keys())].rename(columns=result_columns).sort_values(by='Acquisition Date', ascending=False).drop_duplicates()

    return result

# --- Implementation Example ---
example_author = 'Людмила Петрановская'

print(f"--- Searching for books by '{example_author}' acquired up to {YEAR_LIMIT} ---")

# Execute the search
search_results = search_books_by_author_and_year(df, example_author, YEAR_LIMIT)

if not search_results.empty:
    # Format the date for cleaner display
    search_results['Acquisition Date'] = search_results['Acquisition Date'].dt.strftime('%Y-%m-%d')
    print(search_results.to_markdown(index=False))
else:
    print(f"No books found by '{example_author}' acquired up to {YEAR_LIMIT}.")
    
""" Title	Author	Acquisition Date
Минус один? Плюс Один! Приемный ребенок в семье	Людмила Петрановская	2016-12-09
Что делать, если ждет экзамен?	Людмила Петрановская	2016-12-09
Что делать, если…	Людмила Петрановская	2016-12-09
Звёздное небо	Людмила Петрановская	2016-12-09
Что делать, если… (сборник)	Людмила Петрановская	2016-12-09
Что делать, если… 2	Людмила Петрановская	2016-08-23
Тайная опора. Привязанность в жизни ребенка	Людмила Петрановская	2015-12-10
Если с ребенком трудно	Людмила Петрановская	2015-03-25  """