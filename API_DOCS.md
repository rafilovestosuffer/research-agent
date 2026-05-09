# Finance Tracker API Documentation

## Base URL
```
https://api.finance-tracker.com/v1
```

## Authentication
Include your API key in the request header:
```
Authorization: Bearer YOUR_API_KEY
```

## Endpoints

### Users

#### Get Current User
```
GET /users/me
```

**Response:**
```json
{
  "id": 1,
  "username": "johndoe",
  "email": "john@example.com",
  "created_at": "2024-01-15T10:30:00Z"
}
```

#### Update User
```
PATCH /users/me
```

**Request Body:**
```json
{
  "username": "newusername",
  "email": "newemail@example.com"
}
```

### Accounts

#### List Accounts
```
GET /accounts
```

#### Create Account
```
POST /accounts
```

**Request Body:**
```json
{
  "name": "Savings Account",
  "account_type": "savings",
  "balance": 5000.00,
  "currency": "USD"
}
```

#### Get Account
```
GET /accounts/{id}
```

#### Update Account
```
PUT /accounts/{id}
```

#### Delete Account
```
DELETE /accounts/{id}
```

### Transactions

#### List Transactions
```
GET /transactions?account_id=1&start_date=2024-01-01&end_date=2024-01-31
```

#### Create Transaction
```
POST /transactions
```

**Request Body:**
```json
{
  "account_id": 1,
  "amount": 150.00,
  "transaction_type": "expense",
  "category_id": 1,
  "description": "Grocery shopping",
  "date": "2024-01-15"
}
```

#### Get Transaction
```
GET /transactions/{id}
```

#### Update Transaction
```
PATCH /transactions/{id}
```

#### Delete Transaction
```
DELETE /transactions/{id}
```

### Categories

#### List Categories
```
GET /categories
```

#### Create Category
```
POST /categories
```

### Budgets

#### List Budgets
```
GET /budgets
```

#### Get Budget Summary
```
GET /budgets/summary
```

**Response:**
```json
{
  "budgets": [...],
  "total_budgeted": 3000.00,
  "total_spent": 2500.00,
  "remaining": 500.00
}
```

## Error Responses

All errors follow this format:
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input data",
    "details": [...]
  }
}
```

## Rate Limiting
- 100 requests per minute for authenticated users
- 20 requests per minute for unauthenticated requests