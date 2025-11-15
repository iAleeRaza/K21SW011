"""
Automated API Testing Script
Tests all CRUD operations and error scenarios
"""

import requests
import json
from typing import Dict, Any
import sys

# Configuration
BASE_URL = "http://localhost:3000/api"
VERBOSE = True


class Colors:
    """ANSI color codes for terminal output"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


class APITester:
    """API Testing Class"""
    
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.passed = 0
        self.failed = 0
        self.test_product_id = 101
    
    def print_header(self, text: str):
        """Print formatted header"""
        print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.BLUE}{text}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.RESET}\n")
    
    def print_test(self, test_name: str, passed: bool, message: str = ""):
        """Print test result"""
        status = f"{Colors.GREEN}✓ PASS{Colors.RESET}" if passed else f"{Colors.RED}✗ FAIL{Colors.RESET}"
        print(f"{status} - {test_name}")
        if message and (not passed or VERBOSE):
            print(f"      {message}")
        
        if passed:
            self.passed += 1
        else:
            self.failed += 1
    
    def test_health_check(self):
        """Test health check endpoint"""
        self.print_header("TEST 1: Health Check")
        
        try:
            response = requests.get(f"{self.base_url}/health")
            
            self.print_test(
                "Health endpoint responds",
                response.status_code == 200,
                f"Status: {response.status_code}"
            )
            
            data = response.json()
            self.print_test(
                "Health check returns status",
                'status' in data and data['status'] == 'healthy',
                f"Response: {json.dumps(data, indent=2)}"
            )
        
        except Exception as e:
            self.print_test("Health check", False, f"Error: {str(e)}")
    
    def test_create_product(self):
        """Test creating a new product"""
        self.print_header("TEST 2: Create Product (POST)")
        
        product_data = {
            "id": self.test_product_id,
            "name": "Laptop",
            "price": 1200.50,
            "category": "Electronics"
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/products",
                json=product_data,
                headers={"Content-Type": "application/json"}
            )
            
            self.print_test(
                "Create product returns 201",
                response.status_code == 201,
                f"Status: {response.status_code}"
            )
            
            if response.status_code == 201:
                data = response.json()
                
                self.print_test(
                    "Response contains ID",
                    'id' in data and data['id'] == self.test_product_id,
                    f"ID: {data.get('id')}"
                )
                
                self.print_test(
                    "Response contains name",
                    'name' in data and data['name'] == "Laptop",
                    f"Name: {data.get('name')}"
                )
                
                self.print_test(
                    "Response contains price",
                    'price' in data and data['price'] == 1200.50,
                    f"Price: {data.get('price')}"
                )
                
                self.print_test(
                    "Response contains category",
                    'category' in data and data['category'] == "Electronics",
                    f"Category: {data.get('category')}"
                )
                
                self.print_test(
                    "Response contains createdAt timestamp",
                    'createdAt' in data,
                    f"CreatedAt: {data.get('createdAt')}"
                )
        
        except Exception as e:
            self.print_test("Create product", False, f"Error: {str(e)}")
    
    def test_get_all_products(self):
        """Test getting all products"""
        self.print_header("TEST 3: Get All Products (GET)")
        
        try:
            response = requests.get(f"{self.base_url}/products")
            
            self.print_test(
                "Get all products returns 200",
                response.status_code == 200,
                f"Status: {response.status_code}"
            )
            
            if response.status_code == 200:
                data = response.json()
                
                self.print_test(
                    "Response is an array",
                    isinstance(data, list),
                    f"Type: {type(data).__name__}"
                )
                
                self.print_test(
                    "Array contains products",
                    len(data) > 0,
                    f"Count: {len(data)} products"
                )
                
                if len(data) > 0:
                    product = data[0]
                    required_fields = ['id', 'name', 'price', 'category']
                    has_fields = all(field in product for field in required_fields)
                    
                    self.print_test(
                        "Products have required fields",
                        has_fields,
                        f"Fields: {list(product.keys())}"
                    )
        
        except Exception as e:
            self.print_test("Get all products", False, f"Error: {str(e)}")
    
    def test_get_single_product(self):
        """Test getting a single product by ID"""
        self.print_header("TEST 4: Get Single Product (GET)")
        
        try:
            response = requests.get(f"{self.base_url}/products/{self.test_product_id}")
            
            self.print_test(
                "Get single product returns 200",
                response.status_code == 200,
                f"Status: {response.status_code}"
            )
            
            if response.status_code == 200:
                data = response.json()
                
                self.print_test(
                    "Response has correct ID",
                    data.get('id') == self.test_product_id,
                    f"ID: {data.get('id')}"
                )
                
                self.print_test(
                    "Product has correct data",
                    data.get('name') == "Laptop" and data.get('price') == 1200.50,
                    f"Name: {data.get('name')}, Price: {data.get('price')}"
                )
        
        except Exception as e:
            self.print_test("Get single product", False, f"Error: {str(e)}")
    
    def test_update_product(self):
        """Test updating a product"""
        self.print_header("TEST 5: Update Product (PUT)")
        
        update_data = {
            "name": "Gaming Laptop",
            "price": 1500.00,
            "category": "Electronics"
        }
        
        try:
            response = requests.put(
                f"{self.base_url}/products/{self.test_product_id}",
                json=update_data,
                headers={"Content-Type": "application/json"}
            )
            
            self.print_test(
                "Update product returns 200",
                response.status_code == 200,
                f"Status: {response.status_code}"
            )
            
            if response.status_code == 200:
                data = response.json()
                
                self.print_test(
                    "Product name updated",
                    data.get('name') == "Gaming Laptop",
                    f"New name: {data.get('name')}"
                )
                
                self.print_test(
                    "Product price updated",
                    data.get('price') == 1500.00,
                    f"New price: {data.get('price')}"
                )
                
                self.print_test(
                    "Response contains updatedAt timestamp",
                    'updatedAt' in data,
                    f"UpdatedAt: {data.get('updatedAt')}"
                )
                
                # Verify update persisted
                verify_response = requests.get(f"{self.base_url}/products/{self.test_product_id}")
                if verify_response.status_code == 200:
                    verify_data = verify_response.json()
                    self.print_test(
                        "Update persisted correctly",
                        verify_data.get('name') == "Gaming Laptop",
                        f"Verified name: {verify_data.get('name')}"
                    )
        
        except Exception as e:
            self.print_test("Update product", False, f"Error: {str(e)}")
    
    def test_delete_product(self):
        """Test deleting a product"""
        self.print_header("TEST 6: Delete Product (DELETE)")
        
        try:
            response = requests.delete(f"{self.base_url}/products/{self.test_product_id}")
            
            self.print_test(
                "Delete product returns 204",
                response.status_code == 204,
                f"Status: {response.status_code}"
            )
            
            self.print_test(
                "Delete response body is empty",
                len(response.content) == 0,
                f"Content length: {len(response.content)}"
            )
            
            # Verify deletion
            verify_response = requests.get(f"{self.base_url}/products/{self.test_product_id}")
            self.print_test(
                "Product no longer exists (404)",
                verify_response.status_code == 404,
                f"Verification status: {verify_response.status_code}"
            )
        
        except Exception as e:
            self.print_test("Delete product", False, f"Error: {str(e)}")
    
    def test_error_not_found(self):
        """Test 404 error for non-existent product"""
        self.print_header("TEST 7: Error Handling - 404 Not Found")
        
        non_existent_id = 99999
        
        try:
            # Test GET
            response = requests.get(f"{self.base_url}/products/{non_existent_id}")
            self.print_test(
                "GET non-existent product returns 404",
                response.status_code == 404,
                f"Status: {response.status_code}"
            )
            
            if response.status_code == 404:
                data = response.json()
                self.print_test(
                    "404 response contains error message",
                    'error' in data and 'message' in data,
                    f"Error: {data.get('error')}"
                )
            
            # Test PUT
            response = requests.put(
                f"{self.base_url}/products/{non_existent_id}",
                json={"name": "Test"},
                headers={"Content-Type": "application/json"}
            )
            self.print_test(
                "PUT non-existent product returns 404",
                response.status_code == 404,
                f"Status: {response.status_code}"
            )
            
            # Test DELETE
            response = requests.delete(f"{self.base_url}/products/{non_existent_id}")
            self.print_test(
                "DELETE non-existent product returns 404",
                response.status_code == 404,
                f"Status: {response.status_code}"
            )
        
        except Exception as e:
            self.print_test("404 error handling", False, f"Error: {str(e)}")
    
    def test_error_bad_request(self):
        """Test 400 error for invalid data"""
        self.print_header("TEST 8: Error Handling - 400 Bad Request")
        
        try:
            # Test missing required field
            invalid_data = {
                "id": 102,
                "name": "Test Product",
                "category": "Test"
                # Missing 'price' field
            }
            
            response = requests.post(
                f"{self.base_url}/products",
                json=invalid_data,
                headers={"Content-Type": "application/json"}
            )
            
            self.print_test(
                "POST with missing field returns 400",
                response.status_code == 400,
                f"Status: {response.status_code}"
            )
            
            if response.status_code == 400:
                data = response.json()
                self.print_test(
                    "400 response contains error details",
                    'error' in data and 'message' in data,
                    f"Message: {data.get('message')}"
                )
            
            # Test invalid data type
            invalid_type_data = {
                "id": 103,
                "name": "Test Product",
                "price": "invalid_price",  # Should be a number
                "category": "Test"
            }
            
            response = requests.post(
                f"{self.base_url}/products",
                json=invalid_type_data,
                headers={"Content-Type": "application/json"}
            )
            
            self.print_test(
                "POST with invalid data type returns 400",
                response.status_code == 400,
                f"Status: {response.status_code}"
            )
        
        except Exception as e:
            self.print_test("400 error handling", False, f"Error: {str(e)}")
    
    def test_error_conflict(self):
        """Test 409 error for duplicate product"""
        self.print_header("TEST 9: Error Handling - 409 Conflict")
        
        duplicate_id = 1  # Using existing sample product ID
        
        try:
            # Try to create product with existing ID
            duplicate_data = {
                "id": duplicate_id,
                "name": "Duplicate Product",
                "price": 100.00,
                "category": "Test"
            }
            
            response = requests.post(
                f"{self.base_url}/products",
                json=duplicate_data,
                headers={"Content-Type": "application/json"}
            )
            
            self.print_test(
                "POST with duplicate ID returns 409",
                response.status_code == 409,
                f"Status: {response.status_code}"
            )
            
            if response.status_code == 409:
                data = response.json()
                self.print_test(
                    "409 response contains conflict message",
                    'error' in data and data.get('error') == 'Conflict',
                    f"Error: {data.get('error')}"
                )
        
        except Exception as e:
            self.print_test("409 error handling", False, f"Error: {str(e)}")
    
    def print_summary(self):
        """Print test summary"""
        self.print_header("TEST SUMMARY")
        
        total = self.passed + self.failed
        pass_rate = (self.passed / total * 100) if total > 0 else 0
        
        print(f"Total Tests: {Colors.BOLD}{total}{Colors.RESET}")
        print(f"Passed: {Colors.GREEN}{self.passed}{Colors.RESET}")
        print(f"Failed: {Colors.RED}{self.failed}{Colors.RESET}")
        print(f"Pass Rate: {Colors.BOLD}{pass_rate:.1f}%{Colors.RESET}")
        
        if self.failed == 0:
            print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 All tests passed!{Colors.RESET}\n")
        else:
            print(f"\n{Colors.YELLOW}{Colors.BOLD}⚠️  Some tests failed. Please review.{Colors.RESET}\n")
    
    def run_all_tests(self):
        """Run all test suites"""
        print(f"\n{Colors.BOLD}{Colors.BLUE}")
        print("╔════════════════════════════════════════════════════════════════════╗")
        print("║         PRODUCT API - AUTOMATED TEST SUITE                        ║")
        print("║         Testing all CRUD operations and error scenarios           ║")
        print("╚════════════════════════════════════════════════════════════════════╝")
        print(f"{Colors.RESET}")
        
        # Check if API is running
        try:
            requests.get(f"{self.base_url}/health", timeout=2)
        except requests.exceptions.RequestException:
            print(f"\n{Colors.RED}ERROR: Cannot connect to API at {self.base_url}{Colors.RESET}")
            print(f"{Colors.YELLOW}Please ensure the API server is running with: python app.py{Colors.RESET}\n")
            sys.exit(1)
        
        # Run test suites
        self.test_health_check()
        self.test_create_product()
        self.test_get_all_products()
        self.test_get_single_product()
        self.test_update_product()
        self.test_delete_product()
        self.test_error_not_found()
        self.test_error_bad_request()
        self.test_error_conflict()
        
        # Print summary
        self.print_summary()
        
        # Return exit code
        return 0 if self.failed == 0 else 1


if __name__ == "__main__":
    tester = APITester(BASE_URL)
    exit_code = tester.run_all_tests()
    sys.exit(exit_code)
