# Assignment 2 - Bank API

This project is a simple banking API built with Python and the FastAPI framework. It provides basic banking functionalities like user authentication, depositing funds, and transferring money between users. The application uses an in-memory dictionary to store user data.

## Features

- **User Authentication:** Verifies user credentials (name and PIN).
- **Deposit Funds:** Allows users to deposit money into their accounts.
- **Bank Transfer:** Enables fund transfers between different users.

## API Endpoints

The following endpoints are available:

- `GET /`: Returns a welcome message.
- `POST /authenticate`: Authenticates a user and returns their balance.
- `POST /deposit`: Adds a specified amount to a user's balance.
- `POST /bank-transfer`: Transfers a specified amount from one user to another.

### `POST /authenticate`

**Request Body:**
```json
{
  "name": "string",
  "pin_number": "integer"
}
```

**Successful Response:**
```json
{
  "name": "string",
  "bank_balance": "float"
}
```

### `POST /deposit`

**Request Body:**
```json
{
  "name": "string",
  "amount": "float"
}
```

**Successful Response:**
```json
{
  "message": "string"
}
```

### `POST /bank-transfer`

**Request Body:**
```json
{
  "sender_name": "string",
  "recipient_name": "string",
  "amount": "float"
}
```

**Successful Response:**
```json
{
  "message": "string",
  "sender_new_balance": "float",
  "recipient_new_balance": "float"
}
```

## Installation and Usage

To get started with this project, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd assignment-2
   ```

2. **Install the dependencies:**
   Make sure you have Python 3.12 or higher installed.
   ```bash
   pip install -r requirements.txt
   ```
   *Note: If a `requirements.txt` file is not available, you can install the dependencies directly from `pyproject.toml` or manually:*
   ```bash
   pip install "fastapi>=0.122.0" "uvicorn[standard]>=0.38.0"
   ```

3. **Run the application:**
   ```bash
   uvicorn main:app --reload
   ```
   The application will be accessible at `http://127.0.0.1:8000`.

## Technologies Used

- Python
- FastAPI
- Uvicorn
