# Random User Data Fetcher

## Project Overview

This is a beginner-friendly Python API project that fetches random user information from a public API.

The program sends an HTTP GET request to the FreeAPI endpoint, processes the JSON response, and displays the user's username and country.

## Technologies Used

- **Python** – Programming language
- **Requests** – To send HTTP requests to the API
- **JSON** – To work with API response data
- **FreeAPI** – Public random user API

## Project Features

- Fetches random user information from an API.
- Sends GET requests using the Python Requests library.
- Converts the API response into JSON data.
- Extracts the username from the response.
- Extracts the user's country.
- Checks whether the API response was successful.
- Handles exceptions using `try-except`.

## Project Structure

```text
freeapi-users/
│
├── freeapiusers.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd freeapi-users
```

### 3. Install the required library

```bash
pip install requests
```

## How to Run

Execute the following command in your terminal:

```bash
python freeapiusers.py
```

## Sample Output

```text
Username is :  random_username
Country name is : United States
```

*Note: The actual username and country will vary because the API returns random user data.*

## How the Project Works

1. The program sends a GET request to the FreeAPI endpoint.
2. The API returns user information in JSON format.
3. The program checks whether the response is successful.
4. It extracts the username from `login`.
5. It extracts the country from `location`.
6. The function returns both values.
7. The main function displays the username and country.

## Key Python Concepts Practiced

- Python functions
- API integration
- HTTP GET requests
- JSON response handling
- Dictionary access and nested dictionaries
- Conditional statements
- Exception handling
- Main function and `if __name__ == "__main__"`

## Future Improvements

- Fetch multiple random users.
- Add API timeout handling.
- Add HTTP status code validation.
- Save fetched user information into a JSON or CSV file.
- Add logging instead of relying only on print statements.

## Author

**Python & Data Engineering Practice Project**

This project is part of my journey to learn Python, APIs, JSON, and practical data engineering concepts.