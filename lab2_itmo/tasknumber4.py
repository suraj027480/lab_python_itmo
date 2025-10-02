import xml.etree.ElementTree as ET

file_name = 'currency.xml'

try:
    # 1. Read the file content in binary mode
    with open(file_name, 'rb') as f:
        binary_content = f.read()

    # 2. Decode the binary content using the specified encoding (windows-1251),
    xml_content = binary_content.decode('windows-1251', errors='ignore')

    # 3. Parse the XML string content
    root = ET.fromstring(xml_content)

    names = []
    values = []

    # 4. Iterate through all <Valute> elements
    for valute in root.findall('Valute'):
        # Extract Name
        name_element = valute.find('Name')
        if name_element is not None:
           
            try:
                clean_name = name_element.text.encode('windows-1251').decode('utf-8')
                names.append(clean_name)
            except UnicodeDecodeError:
                names.append(name_element.text)

        # Extract Value
        value_element = valute.find('Value')
        if value_element is not None:
            # Type conversion: replace comma decimal separator with a dot and convert to float
            try:
                value_str = value_element.text.strip().replace(',', '.')
                value_float = float(value_str)
                values.append(value_float)
            except ValueError:
                values.append(None) # Handle conversion errors

except FileNotFoundError:
    print(f"Error: File '{file_name}' not found.")
    names, values = [], []
except Exception as e:
    print(f"An unexpected error occurred: {e}")
    names, values = [], []

# Example output print statements:
print(f"Name List (First 5): {names[:5]}")
print(f"Value List (First 5): {values[:5]}")