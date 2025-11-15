"""
Product API - Flask REST API Application
Implements CRUD operations for Product entity
"""

from flask import Flask, request, jsonify
from datetime import datetime
from typing import Dict, List, Optional
import os

app = Flask(__name__)

# In-memory database (for demonstration)
products_db: Dict[int, dict] = {}

# Configuration
app.config['JSON_SORT_KEYS'] = False


class ProductValidator:
    """Validates product data"""
    
    @staticmethod
    def validate_product_data(data: dict, is_update: bool = False) -> tuple[bool, Optional[str]]:
        """
        Validate product data
        Returns: (is_valid, error_message)
        """
        required_fields = ['name', 'price', 'category']
        if not is_update:
            required_fields.append('id')
        
        # Check for missing fields
        missing_fields = [field for field in required_fields if field not in data]
        if missing_fields and not is_update:
            return False, f"Missing required field: {missing_fields[0]}"
        
        # Validate data types
        if 'id' in data:
            if not isinstance(data['id'], int):
                return False, "Invalid data type for field: id. Expected number, received string"
        
        if 'name' in data:
            if not isinstance(data['name'], str) or not data['name'].strip():
                return False, "Invalid data type for field: name. Expected non-empty string"
        
        if 'price' in data:
            if not isinstance(data['price'], (int, float)) or data['price'] <= 0:
                return False, "Invalid data type for field: price. Expected positive number"
        
        if 'category' in data:
            if not isinstance(data['category'], str) or not data['category'].strip():
                return False, "Invalid data type for field: category. Expected non-empty string"
        
        return True, None


@app.route('/api/products', methods=['POST'])
def create_product():
    """
    Create a new product
    Expected status: 201 Created
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                "error": "Bad Request",
                "message": "Request body is required"
            }), 400
        
        # Validate product data
        is_valid, error_msg = ProductValidator.validate_product_data(data)
        if not is_valid:
            return jsonify({
                "error": "Bad Request",
                "message": error_msg,
                "details": [{
                    "field": error_msg.split(": ")[1] if ": " in error_msg else "unknown",
                    "error": error_msg
                }]
            }), 400
        
        product_id = data['id']
        
        # Check if product already exists
        if product_id in products_db:
            return jsonify({
                "error": "Conflict",
                "message": f"Product with ID {product_id} already exists"
            }), 409
        
        # Create product
        product = {
            "id": product_id,
            "name": data['name'],
            "price": float(data['price']),
            "category": data['category'],
            "createdAt": datetime.utcnow().isoformat() + 'Z'
        }
        
        products_db[product_id] = product
        
        return jsonify(product), 201
    
    except Exception as e:
        return jsonify({
            "error": "Internal Server Error",
            "message": str(e)
        }), 500


@app.route('/api/products', methods=['GET'])
def get_all_products():
    """
    Get all products
    Expected status: 200 OK
    """
    try:
        products_list = list(products_db.values())
        return jsonify(products_list), 200
    
    except Exception as e:
        return jsonify({
            "error": "Internal Server Error",
            "message": str(e)
        }), 500


@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id: int):
    """
    Get a single product by ID
    Expected status: 200 OK or 404 Not Found
    """
    try:
        if product_id not in products_db:
            return jsonify({
                "error": "Product not found",
                "message": f"No product exists with ID: {product_id}"
            }), 404
        
        return jsonify(products_db[product_id]), 200
    
    except Exception as e:
        return jsonify({
            "error": "Internal Server Error",
            "message": str(e)
        }), 500


@app.route('/api/products/<int:product_id>', methods=['PUT'])
def update_product(product_id: int):
    """
    Update an existing product
    Expected status: 200 OK or 404 Not Found
    """
    try:
        if product_id not in products_db:
            return jsonify({
                "error": "Product not found",
                "message": f"Cannot update. No product exists with ID: {product_id}"
            }), 404
        
        data = request.get_json()
        
        if not data:
            return jsonify({
                "error": "Bad Request",
                "message": "Request body is required"
            }), 400
        
        # Validate update data
        is_valid, error_msg = ProductValidator.validate_product_data(data, is_update=True)
        if not is_valid:
            return jsonify({
                "error": "Bad Request",
                "message": error_msg,
                "details": [{
                    "field": error_msg.split(": ")[1] if ": " in error_msg else "unknown",
                    "error": error_msg
                }]
            }), 400
        
        # Update product
        product = products_db[product_id]
        
        if 'name' in data:
            product['name'] = data['name']
        if 'price' in data:
            product['price'] = float(data['price'])
        if 'category' in data:
            product['category'] = data['category']
        
        product['updatedAt'] = datetime.utcnow().isoformat() + 'Z'
        
        return jsonify(product), 200
    
    except Exception as e:
        return jsonify({
            "error": "Internal Server Error",
            "message": str(e)
        }), 500


@app.route('/api/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id: int):
    """
    Delete a product
    Expected status: 204 No Content or 404 Not Found
    """
    try:
        if product_id not in products_db:
            return jsonify({
                "error": "Product not found",
                "message": f"Cannot delete. No product exists with ID: {product_id}"
            }), 404
        
        del products_db[product_id]
        
        return '', 204
    
    except Exception as e:
        return jsonify({
            "error": "Internal Server Error",
            "message": str(e)
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat() + 'Z',
        "products_count": len(products_db)
    }), 200


@app.route('/', methods=['GET'])
def index():
    """Root endpoint with API information"""
    return jsonify({
        "message": "Product API - CRUD Operations",
        "version": "1.0.0",
        "endpoints": {
            "create": "POST /api/products",
            "read_all": "GET /api/products",
            "read_one": "GET /api/products/<id>",
            "update": "PUT /api/products/<id>",
            "delete": "DELETE /api/products/<id>",
            "health": "GET /api/health"
        },
        "documentation": "See Product_API_Testing_Plan.md for complete API documentation"
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        "error": "Not Found",
        "message": "The requested endpoint does not exist"
    }), 404


@app.errorhandler(405)
def method_not_allowed(error):
    """Handle 405 errors"""
    return jsonify({
        "error": "Method Not Allowed",
        "message": "The HTTP method is not allowed for this endpoint"
    }), 405


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }), 500


if __name__ == '__main__':
    # Add some sample data for testing
    sample_products = [
        {
            "id": 1,
            "name": "Wireless Mouse",
            "price": 25.99,
            "category": "Accessories",
            "createdAt": datetime.utcnow().isoformat() + 'Z'
        },
        {
            "id": 2,
            "name": "USB-C Cable",
            "price": 12.50,
            "category": "Accessories",
            "createdAt": datetime.utcnow().isoformat() + 'Z'
        }
    ]
    
    for product in sample_products:
        products_db[product['id']] = product
    
    # Run the application
    port = int(os.environ.get('PORT', 3000))
    print(f"\n{'='*60}")
    print(f"🚀 Product API Server Starting...")
    print(f"{'='*60}")
    print(f"📍 Base URL: http://localhost:{port}/api")
    print(f"📖 Documentation: Product_API_Testing_Plan.md")
    print(f"🔍 Health Check: http://localhost:{port}/api/health")
    print(f"📊 Sample products loaded: {len(products_db)}")
    print(f"{'='*60}\n")
    
    app.run(debug=True, host='0.0.0.0', port=port)
