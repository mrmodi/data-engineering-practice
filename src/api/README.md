# Random User Data Fetcher

A Python-based API integration project developed as part of my structured Data Engineering learning roadmap.

## Project Overview

This project demonstrates the fundamentals of API-based data ingestion using Python, REST APIs and JSON.

The program sends an HTTP GET request to the FreeAPI endpoint, processes the JSON response, extracts relevant user information and displays the user's username and country.

The objective is to understand how Python applications communicate with external data sources, process structured API responses and handle basic execution errors.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and data processing |
| Requests | Sending HTTP requests |
| REST API | Retrieving external data |
| JSON | Processing structured API responses |
| FreeAPI | Public random user data source |

## Project Features

- Fetch random user information from a public API.
- Send HTTP GET requests using the Python Requests library.
- Parse JSON responses into Python data structures.
- Check the API response success indicator.
- Extract information from nested dictionaries.
- Retrieve the username and country.
- Return extracted values using reusable Python functions.
- Handle execution exceptions using try-except.
- Display extracted user information in the terminal.

## Data Processing Workflow

```mermaid
flowchart TD
    A[FreeAPI Endpoint] --> B[HTTP GET Request]
    B --> C[JSON Response]
    C --> D{Successful Response?}
    D -->|Yes| E[Extract User Information]
    D -->|No| F[Handle Error]
    E --> G[Extract Username and Country]
    G --> H[Display Results]
```

## Project Structure

```text
freeapi-users/
│
├── freeapiusers.py
└── README.md
```

| File | Description |
|---|---|
| freeapiusers.py | API request, JSON processing, data extraction and exception handling |
| README.md | Project documentation and execution instructions |

## Installation and Setup

### Prerequisites

- Python 3.10 or a compatible version
- Git
- Internet connection

### 1. Clone the Repository

```bash
git clone https://github.com/mrmodi/data-engineering-practice.git
```

### 2. Navigate to the Repository

```bash
cd data-engineering-practice
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Alternatively, install only the dependency required for this project:

```bash
python -m pip install requests
```

### 6. Navigate to the Project Directory

Locate and navigate to the freeapi-users project directory within the repository.

## How to Run

Execute the following command from the project directory:

```bash
python freeapiusers.py
```

## Sample Output

```text
Username is :  random_username
Country name is : United States
```

The actual username and country will vary because the API returns random user information.

## How the Project Works

### 1. API Request

The program sends an HTTP GET request to the FreeAPI random user endpoint using the Requests library.

### 2. JSON Response Processing

The API returns structured user information in JSON format. The response is parsed into Python data structures for further processing.

### 3. Response Validation

The program checks the API response success indicator before extracting user information.

### 4. Data Extraction

The required information is extracted from nested dictionaries.

| Required Information | JSON Field |
|---|---|
| Username | login → username |
| Country | location → country |

### 5. Return Extracted Data

The function returns the extracted username and country to the calling function.

### 6. Display Results

The main function displays the extracted user information in the terminal.

### 7. Exception Handling

Basic exception handling is implemented using try-except to handle errors encountered during API communication or data processing.

## Key Python Concepts Practised

- Python functions
- Function return values
- API integration
- HTTP GET requests
- JSON response handling
- Python dictionaries
- Nested dictionary access
- Conditional statements
- Exception handling
- Main function
- Python execution entry point using `if __name__ == "__main__"`

## Data Engineering Concepts Demonstrated

| Concept | Practical Implementation |
|---|---|
| Data ingestion | Retrieving data from an external API |
| Structured data processing | Parsing JSON responses |
| Data extraction | Selecting required fields from nested dictionaries |
| Response validation | Checking the API response success indicator |
| Error handling | Handling exceptions during execution |
| Code reusability | Organizing processing logic using functions |

## Learning Outcomes

Through this project, I developed practical experience in:

- Understanding how applications communicate with external APIs.
- Retrieving structured data from external sources.
- Processing JSON responses using Python.
- Extracting required information from nested data structures.
- Implementing basic response validation.
- Handling API-related execution errors.
- Writing reusable Python functions.
- Understanding the fundamentals of API-based data ingestion.

This project establishes a foundation for more advanced data ingestion, validation and database integration workflows.

## Current Limitations

- Retrieves one random user per execution.
- Displays results in the terminal without persistent storage.
- Does not implement dedicated API timeout handling.
- Does not implement explicit HTTP status code validation.
- Does not implement automatic retry mechanisms.
- Does not include structured logging or automated unit tests.

## Future Improvements

The following features are planned for