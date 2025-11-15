# Product API - Python Flask REST API

A complete RESTful API implementation for Product CRUD operations using Flask.

## 📋 Features

- ✅ Complete CRUD operations (Create, Read, Update, Delete)
- ✅ Proper HTTP status codes (201, 200, 204, 404, 400, 409)
- ✅ Input validation and error handling
- ✅ JSON request/response format
- ✅ RESTful API design principles
- ✅ In-memory database for quick testing
- ✅ Sample data preloaded
- ✅ Health check endpoint

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or navigate to the project directory**:
   ```powershell
   cd c:\Users\zarar\Downloads\K21SW011
   ```

2. **Create a virtual environment** (recommended):
   ```powershell
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

4. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

### Running the Server

Start the Flask server:
```powershell
python app.py
```

The server will start on `http://localhost:3000`

You should see output like:
```
============================================================
🚀 Product API Server Starting...
============================================================
📍 Base URL: http://localhost:3000/api
📖 Documentation: Product_API_Testing_Plan.md
🔍 Health Check: http://localhost:3000/api/health
📊 Sample products loaded: 2
============================================================
```

## 📡 API Endpoints

### Base URL
```
http://localhost:3000/api
```

### Available Endpoints

| Method | Endpoint | Description | Status Code |
|--------|----------|-------------|-------------|
| GET | `/` | API information | 200 |
| GET | `/api/health` | Health check | 200 |
| POST | `/api/products` | Create new product | 201 |
| GET | `/api/products` | Get all products | 200 |
| GET | `/api/products/<id>` | Get product by ID | 200 / 404 |
| PUT | `/api/products/<id>` | Update product | 200 / 404 |
| DELETE | `/api/products/<id>` | Delete product | 204 / 404 |

## 🧪 Testing the API

### Option 1: Using Postman

1. Open the `Product_API_Testing_Plan.md` file
2. Follow the Postman setup instructions
3. Set environment variable: `base_url = http://localhost:3000/api`
4. Import or create the requests from the documentation
5. Run the test collection

### Option 2: Using cURL (PowerShell)

**Health Check:**
```powershell
curl http://localhost:3000/api/health
```

**Create Product:**
```powershell
curl -X POST http://localhost:3000/api/products `
  -H "Content-Type: application/json" `
  -d '{\"id\": 101, \"name\": \"Laptop\", \"price\": 1200.50, \"category\": \"Electronics\"}'
```

**Get All Products:**
```powershell
curl http://localhost:3000/api/products
```

**Get Single Product:**
```powershell
curl http://localhost:3000/api/products/101
```

**Update Product:**
```powershell
curl -X PUT http://localhost:3000/api/products/101 `
  -H "Content-Type: application/json" `
  -d '{\"name\": \"Gaming Laptop\", \"price\": 1500.00, \"category\": \"Electronics\"}'
```

**Delete Product:**
```powershell
curl -X DELETE http://localhost:3000/api/products/101
```

### Option 3: Using Python Test Script

Run the included test script:
```powershell
python test_api.py
```

## 📊 Product Data Structure

```json
{
  "id": 101,
  "name": "Laptop",
  "price": 1200.50,
  "category": "Electronics",
  "createdAt": "2025-11-15T10:30:00Z",
  "updatedAt": "2025-11-15T11:30:00Z"
}
```

### Field Specifications

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | integer | Yes (POST) | Unique product identifier |
| `name` | string | Yes | Product name |
| `price` | number | Yes | Product price (must be positive) |
| `category` | string | Yes | Product category |
| `createdAt` | string | Auto | ISO 8601 timestamp (UTC) |
| `updatedAt` | string | Auto | ISO 8601 timestamp (UTC) |

## ⚠️ Error Responses

### 400 Bad Request
```json
{
  "error": "Bad Request",
  "message": "Missing required field: price",
  "details": [
    {
      "field": "price",
      "error": "This field is required"
    }
  ]
}
```

### 404 Not Found
```json
{
  "error": "Product not found",
  "message": "No product exists with ID: 99999"
}
```

### 409 Conflict
```json
{
  "error": "Conflict",
  "message": "Product with ID 101 already exists"
}
```

## 🛠️ Development

### Project Structure
```
K21SW011/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── test_api.py                     # Automated test script
├── README.md                       # This file
├── Product_API_Testing_Plan.md    # Complete API testing documentation
└── .env                           # Environment variables (optional)
```

### Adding a Database

To use a real database instead of in-memory storage:

1. **SQLite** (simplest):
   ```powershell
   pip install flask-sqlalchemy
   ```

2. **PostgreSQL**:
   ```powershell
   pip install flask-sqlalchemy psycopg2-binary
   ```

3. **MongoDB**:
   ```powershell
   pip install flask-pymongo
   ```

See `app.py` comments for integration points.

### Environment Variables

Create a `.env` file:
```env
FLASK_ENV=development
FLASK_DEBUG=True
PORT=3000
DATABASE_URL=sqlite:///products.db
```

## 📝 API Usage Examples

### Complete CRUD Flow

```python
import requests

base_url = "http://localhost:3000/api"

# 1. Create a product
product = {
    "id": 101,
    "name": "Laptop",
    "price": 1200.50,
    "category": "Electronics"
}
response = requests.post(f"{base_url}/products", json=product)
print(f"Created: {response.status_code}")  # 201

# 2. Get all products
response = requests.get(f"{base_url}/products")
print(f"All products: {response.json()}")  # List of products

# 3. Get single product
response = requests.get(f"{base_url}/products/101")
print(f"Product 101: {response.json()}")  # Product details

# 4. Update product
update_data = {
    "name": "Gaming Laptop",
    "price": 1500.00
}
response = requests.put(f"{base_url}/products/101", json=update_data)
print(f"Updated: {response.status_code}")  # 200

# 5. Delete product
response = requests.delete(f"{base_url}/products/101")
print(f"Deleted: {response.status_code}")  # 204
```

## 🔍 Validation Rules

### Product Creation (POST)
- All fields required: `id`, `name`, `price`, `category`
- `id` must be a positive integer
- `name` must be a non-empty string
- `price` must be a positive number
- `category` must be a non-empty string
- Product ID must be unique

### Product Update (PUT)
- At least one field required: `name`, `price`, or `category`
- Same type validations as creation
- Product must exist

## 🚦 Status Codes Reference

| Code | Meaning | When Used |
|------|---------|-----------|
| 200 | OK | Successful GET or PUT |
| 201 | Created | Successful POST |
| 204 | No Content | Successful DELETE |
| 400 | Bad Request | Invalid data or missing fields |
| 404 | Not Found | Product doesn't exist |
| 405 | Method Not Allowed | Wrong HTTP method |
| 409 | Conflict | Duplicate product ID |
| 500 | Internal Server Error | Server error |

## 🧹 Stopping the Server

Press `Ctrl + C` in the terminal where the server is running.

## 📚 Additional Resources

- **Complete Testing Guide**: `Product_API_Testing_Plan.md`
- **Flask Documentation**: https://flask.palletsprojects.com/
- **REST API Best Practices**: https://restfulapi.net/

## 🤝 Contributing

This is a demonstration project. Feel free to modify and extend as needed!

## 📄 License

MIT License - Free to use for educational and commercial purposes.

---

**Created**: November 15, 2025  
**Version**: 1.0.0  
**Author**: K21SW011
