# BFHL API Service

A Flask-based REST API service that processes arrays of data according to BFHL (Bajaj Finserv Health Limited) requirements. The service categorizes input data into various types and performs specific operations on them.

## Features

- Processes arrays of mixed data (numbers, alphabets, and special characters)
- Categorizes input into odd numbers, even numbers, alphabets, and special characters
- Creates a concatenated string from alphabets with alternating case
- Provides health check and operation status endpoints
- Includes comprehensive error handling and logging
- CORS enabled

## API Endpoints

### 1. POST /bfhl
Main data processing endpoint that accepts JSON data.

**Request Format:**
```json
{
    "data": ["1", "2", "a", "b", "@", "3"]
}
```

**Response Format:**
```json
{
    "is_success": true,
    "user_id": "john_doe_17091999",
    "email": "john@xyz.com",
    "roll_number": "ABCD123",
    "odd_numbers": ["1", "3"],
    "even_numbers": ["2"],
    "alphabets": ["A", "B"],
    "special_characters": ["@"],
    "sum": "6",
    "concat_string": "Ba"
}
```

### 2. GET /bfhl
Returns operation status code.

**Response:**
```json
{
    "operation_code": 1,
    "message": "BFHL API is operational"
}
```

### 3. GET /
Home route with API information.

### 4. GET /health
Health check endpoint for monitoring.

## Setup and Configuration

### Environment Variables
- `FLASK_DEBUG`: Set to 'true' for debug mode (default: False)
- `FLASK_HOST`: Host to run the server on (default: '0.0.0.0')
- `FLASK_PORT`: Port number for the server (default: 8001)

### Installation

1. Clone the repository
2. Install required dependencies:
```bash
pip install flask flask-cors
```

### Running the Server
```bash
python main.py
```

## Input Validation Rules

- Request body must be JSON
- Data array is required
- Array cannot be empty
- Maximum 1000 items allowed in the array
- Each item is processed as a string

## Error Handling

The API includes comprehensive error handling for:
- 400 Bad Request (invalid input)
- 404 Not Found
- 405 Method Not Allowed
- 500 Internal Server Error

## Logging

The application includes detailed logging with:
- Timestamp
- Log level
- Module name
- Message

## Technical Details

- Built with Flask framework
- Uses Python's typing for type hints
- Implements CORS for cross-origin requests
- Modular design with separate data processing class
- Comprehensive input validation
- Robust error handling

## Security Features

- Input validation and sanitization
- Error message sanitization
- CORS enabled
- Request size limitations

##CMD to run
```bash
gunicorn -w 4 -b 0.0.0.0:8001 main:app
```