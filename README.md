# Contact Book CLI 📒

A command-line interface (CLI) application for managing contacts with the ability to save/load data in CSV or JSON format.

## Features

- Add new contacts (name, phone, email)
- Edit existing contacts
- Delete contacts
- List all contacts
- Save contacts to CSV or JSON format
- Load contacts from CSV or JSON format
- Automatic saving on exit

## Installation

1. Make sure you have Python 3 installed on your system
2. Clone or download this repository
3. No additional dependencies are required (uses only standard Python libraries)

## Usage

Run the application from the command line:

```bash
python contact_book.py
```

### Menu Options

1. **Add Contact**: Add a new contact by providing name, phone, and email
2. **Edit Contact**: Edit an existing contact by selecting its index and providing new values
3. **Delete Contact**: Delete a contact by selecting its index
4. **List Contacts**: Display all contacts with their indices
5. **Save Contacts (CSV)**: Save all contacts to a CSV file
6. **Save Contacts (JSON)**: Save all contacts to a JSON file
7. **Load Contacts (CSV)**: Load contacts from a CSV file
8. **Load Contacts (JSON)**: Load contacts from a JSON file
9. **Exit**: Save contacts to `contacts.json` and exit the application

## Data Persistence

- On startup, the application will automatically load contacts from `contacts.json` if it exists, or from `contacts.csv` if JSON file doesn't exist
- On exit (option 9), contacts are automatically saved to `contacts.json`
- You can manually save/load to/from any CSV or JSON file using the menu options

## File Formats

### CSV Format
```csv
name,phone,email
John Doe,123-456-7890,john@example.com
Jane Smith,987-654-3210,jane@example.com
```

### JSON Format
```json
[
  {
    "name": "John Doe",
    "phone": "123-456-7890",
    "email": "john@example.com"
  },
  {
    "name": "Jane Smith",
    "phone": "987-654-3210",
    "email": "jane@example.com"
  }
]
```

## Example Workflow

1. Run the application: `python contact_book.py`
2. Add a few contacts using option 1
3. List contacts using option 4 to see their indices
4. Edit a contact using option 2 and providing the index
5. Delete a contact using option 3 and providing the index
6. Save contacts to a file using option 5 or 6
7. Exit using option 9 (automatically saves to contacts.json)

## Implementation Details

- Written in Python 3 using only standard libraries
- Object-oriented design with `Contact` and `ContactBook` classes
- Error handling for invalid inputs and file operations
- Supports both CSV and JSON formats for data storage
- Automatic loading of existing data on startup
- Automatic saving of data on exit

## License

This project is open source and available under the MIT License.