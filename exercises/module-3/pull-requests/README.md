# Exercise 3.3: Pull Requests and Code Review

**Objective**: Master GitHub pull requests, code review processes, and collaborative development through PRs.

**Estimated Time**: 80 minutes

**Prerequisites**: 
- Completed Exercises 3.1 and 3.2
- GitHub account with repository access
- Understanding of branch management and collaboration

## Learning Goals

By completing this exercise, you will:
- Create and manage GitHub pull requests
- Practice code review processes and feedback
- Understand PR-based development workflows
- Handle review feedback and iterations
- Experience automated checks and CI integration
- Learn collaborative code quality practices

## Step-by-Step Instructions

### Step 1: Set Up PR-Based Development Project

1. **Create a Python e-commerce API project:**
   ```bash
   mkdir e-commerce-api
   cd e-commerce-api
   git init
   ```

2. **Set up the initial project structure:**
   ```python
   # app.py - Main e-commerce API
   """
   E-commerce API - Pull Request Exercise
   Demonstrates GitHub pull request workflows.
   """
   
   from flask import Flask, request, jsonify
   from datetime import datetime
   import uuid
   import json
   import os
   
   app = Flask(__name__)
   
   class Product:
       """Product model for e-commerce system."""
       
       def __init__(self, name, description, price, category, stock=0):
           self.id = str(uuid.uuid4())
           self.name = name
           self.description = description
           self.price = float(price)
           self.category = category
           self.stock = int(stock)
           self.created_at = datetime.now().isoformat()
           self.updated_at = datetime.now().isoformat()
       
       def to_dict(self):
           """Convert product to dictionary."""
           return {
               'id': self.id,
               'name': self.name,
               'description': self.description,
               'price': self.price,
               'category': self.category,
               'stock': self.stock,
               'created_at': self.created_at,
               'updated_at': self.updated_at
           }
       
       def update(self, **kwargs):
           """Update product fields."""
           for key, value in kwargs.items():
               if hasattr(self, key) and key != 'id':
                   setattr(self, key, value)
           self.updated_at = datetime.now().isoformat()
   
   class ProductManager:
       """Manage product inventory."""
       
       def __init__(self):
           self.products = {}
           self.load_products()
       
       def load_products(self):
           """Load products from JSON file."""
           if os.path.exists('products.json'):
               try:
                   with open('products.json', 'r') as f:
                       data = json.load(f)
                       for product_data in data:
                           product = Product(
                               product_data['name'],
                               product_data['description'],
                               product_data['price'],
                               product_data['category'],
                               product_data['stock']
                           )
                           product.id = product_data['id']
                           product.created_at = product_data['created_at']
                           product.updated_at = product_data['updated_at']
                           self.products[product.id] = product
               except (json.JSONDecodeError, FileNotFoundError):
                   self._create_sample_products()
           else:
               self._create_sample_products()
       
       def _create_sample_products(self):
           """Create sample products for demonstration."""
           sample_products = [
               ("Laptop Pro", "High-performance laptop for professionals", 1299.99, "Electronics", 15),
               ("Wireless Mouse", "Ergonomic wireless mouse with USB receiver", 29.99, "Electronics", 50),
               ("Coffee Mug", "Ceramic coffee mug with motivational quote", 12.99, "Home & Garden", 25),
               ("Python Programming Book", "Complete guide to Python programming", 49.99, "Books", 30),
               ("Gaming Chair", "Comfortable gaming chair with lumbar support", 299.99, "Furniture", 8)
           ]
           
           for name, desc, price, category, stock in sample_products:
               product = Product(name, desc, price, category, stock)
               self.products[product.id] = product
           
           self.save_products()
       
       def save_products(self):
           """Save products to JSON file."""
           try:
               products_data = [product.to_dict() for product in self.products.values()]
               with open('products.json', 'w') as f:
                   json.dump(products_data, f, indent=2)
           except Exception as e:
               print(f"Error saving products: {e}")
       
       def get_all_products(self):
           """Get all products."""
           return [product.to_dict() for product in self.products.values()]
       
       def get_product(self, product_id):
           """Get product by ID."""
           product = self.products.get(product_id)
           return product.to_dict() if product else None
       
       def create_product(self, name, description, price, category, stock=0):
           """Create a new product."""
           product = Product(name, description, price, category, stock)
           self.products[product.id] = product
           self.save_products()
           return product.to_dict()
       
       def update_product(self, product_id, **kwargs):
           """Update an existing product."""
           product = self.products.get(product_id)
           if product:
               product.update(**kwargs)
               self.save_products()
               return product.to_dict()
           return None
       
       def delete_product(self, product_id):
           """Delete a product."""
           if product_id in self.products:
               del self.products[product_id]
               self.save_products()
               return True
           return False
       
       def search_products(self, query, category=None):
           """Search products by name or description."""
           results = []
           query = query.lower()
           
           for product in self.products.values():
               if category and product.category.lower() != category.lower():
                   continue
               
               if (query in product.name.lower() or 
                   query in product.description.lower()):
                   results.append(product.to_dict())
           
           return results
   
   # Global product manager
   product_manager = ProductManager()
   
   @app.route('/health')
   def health_check():
       """Health check endpoint."""
       return jsonify({
           'status': 'healthy',
           'service': 'E-commerce API',
           'version': '1.0.0',
           'timestamp': datetime.now().isoformat(),
           'products_count': len(product_manager.products)
       })
   
   @app.route('/api/products', methods=['GET'])
   def get_products():
       """Get all products with optional filtering."""
       category = request.args.get('category')
       search = request.args.get('search')
       
       if search:
           products = product_manager.search_products(search, category)
       elif category:
           products = [p for p in product_manager.get_all_products() 
                      if p['category'].lower() == category.lower()]
       else:
           products = product_manager.get_all_products()
       
       return jsonify({
           'products': products,
           'count': len(products),
           'timestamp': datetime.now().isoformat()
       })
   
   @app.route('/api/products/<product_id>', methods=['GET'])
   def get_product(product_id):
       """Get a specific product."""
       product = product_manager.get_product(product_id)
       if product:
           return jsonify({'product': product})
       return jsonify({'error': 'Product not found'}), 404
   
   @app.route('/api/products', methods=['POST'])
   def create_product():
       """Create a new product."""
       try:
           data = request.get_json()
           required_fields = ['name', 'description', 'price', 'category']
           
           for field in required_fields:
               if not data.get(field):
                   return jsonify({'error': f'{field} is required'}), 400
           
           product = product_manager.create_product(
               data['name'],
               data['description'],
               data['price'],
               data['category'],
               data.get('stock', 0)
           )
           
           return jsonify({
               'message': 'Product created successfully',
               'product': product
           }), 201
           
       except Exception as e:
           return jsonify({'error': str(e)}), 400
   
   @app.route('/api/products/<product_id>', methods=['PUT'])
   def update_product(product_id):
       """Update an existing product."""
       try:
           data = request.get_json()
           product = product_manager.update_product(product_id, **data)
           
           if product:
               return jsonify({
                   'message': 'Product updated successfully',
                   'product': product
               })
           return jsonify({'error': 'Product not found'}), 404
           
       except Exception as e:
           return jsonify({'error': str(e)}), 400
   
   @app.route('/api/products/<product_id>', methods=['DELETE'])
   def delete_product(product_id):
       """Delete a product."""
       if product_manager.delete_product(product_id):
           return jsonify({'message': 'Product deleted successfully'})
       return jsonify({'error': 'Product not found'}), 404
   
   if __name__ == '__main__':
       app.run(debug=True, host='0.0.0.0', port=5000)
   ```

3. **Create supporting files:**
   ```python
   # requirements.txt
   Flask==2.3.3
   pytest==7.4.2
   pytest-flask==1.2.0
   requests==2.31.0
   black==23.9.1
   flake8==6.1.0
   coverage==7.3.2
   ```

   ```python
   # tests/test_products.py
   """
   Test suite for product management.
   """
   
   import pytest
   import json
   from app import app, product_manager
   
   @pytest.fixture
   def client():
       app.config['TESTING'] = True
       with app.test_client() as client:
           yield client
   
   @pytest.fixture
   def sample_product():
       return {
           'name': 'Test Product',
           'description': 'A test product for unit testing',
           'price': 99.99,
           'category': 'Test',
           'stock': 10
       }
   
   def test_health_check(client):
       """Test health check endpoint."""
       response = client.get('/health')
       assert response.status_code == 200
       data = json.loads(response.data)
       assert data['status'] == 'healthy'
   
   def test_get_products(client):
       """Test getting all products."""
       response = client.get('/api/products')
       assert response.status_code == 200
       data = json.loads(response.data)
       assert 'products' in data
       assert 'count' in data
   
   def test_create_product(client, sample_product):
       """Test creating a new product."""
       response = client.post('/api/products', json=sample_product)
       assert response.status_code == 201
       data = json.loads(response.data)
       assert data['message'] == 'Product created successfully'
       assert 'product' in data
   
   def test_get_single_product(client, sample_product):
       """Test getting a single product."""
       # First create a product
       create_response = client.post('/api/products', json=sample_product)
       product_data = json.loads(create_response.data)
       product_id = product_data['product']['id']
       
       # Then get it
       response = client.get(f'/api/products/{product_id}')
       assert response.status_code == 200
       data = json.loads(response.data)
       assert data['product']['name'] == sample_product['name']
   
   def test_search_products(client):
       """Test product search functionality."""
       response = client.get('/api/products?search=laptop')
       assert response.status_code == 200
       data = json.loads(response.data)
       assert 'products' in data
   ```

   ```bash
   # .gitignore
   __pycache__/
   *.pyc
   *.pyo
   .env
   venv/
   env/
   .pytest_cache/
   .coverage
   htmlcov/
   products.json
   *.log
   .DS_Store
   .vscode/
   .idea/
   ```

   ```yaml
   # .github/workflows/ci.yml
   name: CI Pipeline
   
   on:
     push:
       branches: [ main, develop ]
     pull_request:
       branches: [ main, develop ]
   
   jobs:
     test:
       runs-on: ubuntu-latest
       
       steps:
       - uses: actions/checkout@v3
       
       - name: Set up Python
         uses: actions/setup-python@v4
         with:
           python-version: '3.9'
       
       - name: Install dependencies
         run: |
           python -m pip install --upgrade pip
           pip install -r requirements.txt
       
       - name: Run linting
         run: |
           flake8 app.py --max-line-length=100
           black --check app.py
       
       - name: Run tests
         run: |
           python -m pytest tests/ -v --coverage=app
   ```

4. **Initial commit and GitHub setup:**
   ```bash
   mkdir tests
   mkdir .github/workflows
   
   git add .
   git commit -m "Initial e-commerce API with product management and CI setup"
   
   # Create GitHub repository
   gh repo create e-commerce-api --public --source=. --remote=origin --push
   ```

### Step 2: Create Feature Branch and Pull Request

1. **Create feature branch for shopping cart functionality:**
   ```bash
   git checkout -b feature/shopping-cart
   ```

2. **Implement shopping cart system:**
   ```python
   # cart.py
   """
   Shopping cart management system.
   """
   
   from datetime import datetime
   import json
   import os
   
   class CartItem:
       """Individual item in shopping cart."""
       
       def __init__(self, product_id, product_name, price, quantity=1):
           self.product_id = product_id
           self.product_name = product_name
           self.price = float(price)
           self.quantity = int(quantity)
           self.added_at = datetime.now().isoformat()
       
       def to_dict(self):
           """Convert cart item to dictionary."""
           return {
               'product_id': self.product_id,
               'product_name': self.product_name,
               'price': self.price,
               'quantity': self.quantity,
               'subtotal': self.price * self.quantity,
               'added_at': self.added_at
           }
       
       def update_quantity(self, quantity):
           """Update item quantity."""
           self.quantity = max(0, int(quantity))
   
   class ShoppingCart:
       """Shopping cart for managing customer purchases."""
       
       def __init__(self, cart_id=None):
           self.cart_id = cart_id or str(uuid.uuid4())
           self.items = {}
           self.created_at = datetime.now().isoformat()
           self.updated_at = datetime.now().isoformat()
       
       def add_item(self, product_id, product_name, price, quantity=1):
           """Add item to cart or update quantity if exists."""
           if product_id in self.items:
               self.items[product_id].quantity += quantity
           else:
               self.items[product_id] = CartItem(product_id, product_name, price, quantity)
           
           self.updated_at = datetime.now().isoformat()
       
       def remove_item(self, product_id):
           """Remove item from cart."""
           if product_id in self.items:
               del self.items[product_id]
               self.updated_at = datetime.now().isoformat()
               return True
           return False
       
       def update_item_quantity(self, product_id, quantity):
           """Update quantity of item in cart."""
           if product_id in self.items:
               if quantity <= 0:
                   self.remove_item(product_id)
               else:
                   self.items[product_id].update_quantity(quantity)
                   self.updated_at = datetime.now().isoformat()
               return True
           return False
       
       def get_total(self):
           """Calculate total price of cart."""
           return sum(item.price * item.quantity for item in self.items.values())
       
       def get_item_count(self):
           """Get total number of items in cart."""
           return sum(item.quantity for item in self.items.values())
       
       def clear(self):
           """Clear all items from cart."""
           self.items = {}
           self.updated_at = datetime.now().isoformat()
       
       def to_dict(self):
           """Convert cart to dictionary."""
           return {
               'cart_id': self.cart_id,
               'items': [item.to_dict() for item in self.items.values()],
               'total': self.get_total(),
               'item_count': self.get_item_count(),
               'created_at': self.created_at,
               'updated_at': self.updated_at
           }
   
   class CartManager:
       """Manage multiple shopping carts."""
       
       def __init__(self):
           self.carts = {}
           self.load_carts()
       
       def load_carts(self):
           """Load carts from JSON file."""
           if os.path.exists('carts.json'):
               try:
                   with open('carts.json', 'r') as f:
                       data = json.load(f)
                       for cart_data in data:
                           cart = ShoppingCart(cart_data['cart_id'])
                           cart.created_at = cart_data['created_at']
                           cart.updated_at = cart_data['updated_at']
                           
                           for item_data in cart_data['items']:
                               cart.add_item(
                                   item_data['product_id'],
                                   item_data['product_name'],
                                   item_data['price'],
                                   item_data['quantity']
                               )
                           
                           self.carts[cart.cart_id] = cart
               except (json.JSONDecodeError, FileNotFoundError):
                   pass
       
       def save_carts(self):
           """Save carts to JSON file."""
           try:
               carts_data = [cart.to_dict() for cart in self.carts.values()]
               with open('carts.json', 'w') as f:
                   json.dump(carts_data, f, indent=2)
           except Exception as e:
               print(f"Error saving carts: {e}")
       
       def create_cart(self):
           """Create a new shopping cart."""
           cart = ShoppingCart()
           self.carts[cart.cart_id] = cart
           self.save_carts()
           return cart
       
       def get_cart(self, cart_id):
           """Get cart by ID."""
           return self.carts.get(cart_id)
       
       def delete_cart(self, cart_id):
           """Delete a cart."""
           if cart_id in self.carts:
               del self.carts[cart_id]
               self.save_carts()
               return True
           return False
   
   # Global cart manager
   cart_manager = CartManager()
   ```

3. **Add cart endpoints to main app:**
   ```python
   # Add to app.py imports:
   from cart import cart_manager
   import uuid
   
   # Add cart routes:
   @app.route('/api/carts', methods=['POST'])
   def create_cart():
       """Create a new shopping cart."""
       cart = cart_manager.create_cart()
       return jsonify({
           'message': 'Cart created successfully',
           'cart': cart.to_dict()
       }), 201
   
   @app.route('/api/carts/<cart_id>', methods=['GET'])
   def get_cart(cart_id):
       """Get cart contents."""
       cart = cart_manager.get_cart(cart_id)
       if cart:
           return jsonify({'cart': cart.to_dict()})
       return jsonify({'error': 'Cart not found'}), 404
   
   @app.route('/api/carts/<cart_id>/items', methods=['POST'])
   def add_to_cart(cart_id):
       """Add item to cart."""
       try:
           cart = cart_manager.get_cart(cart_id)
           if not cart:
               return jsonify({'error': 'Cart not found'}), 404
           
           data = request.get_json()
           product_id = data.get('product_id')
           quantity = data.get('quantity', 1)
           
           # Verify product exists
           product = product_manager.get_product(product_id)
           if not product:
               return jsonify({'error': 'Product not found'}), 404
           
           # Check stock availability
           if product['stock'] < quantity:
               return jsonify({'error': 'Insufficient stock'}), 400
           
           cart.add_item(product_id, product['name'], product['price'], quantity)
           cart_manager.save_carts()
           
           return jsonify({
               'message': 'Item added to cart successfully',
               'cart': cart.to_dict()
           })
           
       except Exception as e:
           return jsonify({'error': str(e)}), 400
   
   @app.route('/api/carts/<cart_id>/items/<product_id>', methods=['PUT'])
   def update_cart_item(cart_id, product_id):
       """Update item quantity in cart."""
       try:
           cart = cart_manager.get_cart(cart_id)
           if not cart:
               return jsonify({'error': 'Cart not found'}), 404
           
           data = request.get_json()
           quantity = data.get('quantity', 1)
           
           if cart.update_item_quantity(product_id, quantity):
               cart_manager.save_carts()
               return jsonify({
                   'message': 'Cart item updated successfully',
                   'cart': cart.to_dict()
               })
           return jsonify({'error': 'Item not found in cart'}), 404
           
       except Exception as e:
           return jsonify({'error': str(e)}), 400
   
   @app.route('/api/carts/<cart_id>/items/<product_id>', methods=['DELETE'])
   def remove_from_cart(cart_id, product_id):
       """Remove item from cart."""
       cart = cart_manager.get_cart(cart_id)
       if not cart:
           return jsonify({'error': 'Cart not found'}), 404
       
       if cart.remove_item(product_id):
           cart_manager.save_carts()
           return jsonify({
               'message': 'Item removed from cart successfully',
               'cart': cart.to_dict()
           })
       return jsonify({'error': 'Item not found in cart'}), 404
   
   @app.route('/api/carts/<cart_id>', methods=['DELETE'])
   def clear_cart(cart_id):
       """Clear all items from cart."""
       cart = cart_manager.get_cart(cart_id)
       if not cart:
           return jsonify({'error': 'Cart not found'}), 404
       
       cart.clear()
       cart_manager.save_carts()
       return jsonify({'message': 'Cart cleared successfully'})
   ```

4. **Add tests for cart functionality:**
   ```python
   # tests/test_cart.py
   """
   Test suite for shopping cart functionality.
   """
   
   import pytest
   import json
   from app import app
   from cart import ShoppingCart, CartItem
   
   @pytest.fixture
   def client():
       app.config['TESTING'] = True
       with app.test_client() as client:
           yield client
   
   @pytest.fixture
   def sample_cart_data():
       return {
           'product_id': 'test-product-123',
           'quantity': 2
       }
   
   def test_create_cart(client):
       """Test creating a new shopping cart."""
       response = client.post('/api/carts')
       assert response.status_code == 201
       data = json.loads(response.data)
       assert 'cart' in data
       assert 'cart_id' in data['cart']
   
   def test_cart_item_creation():
       """Test CartItem creation and methods."""
       item = CartItem('prod123', 'Test Product', 29.99, 2)
       assert item.product_id == 'prod123'
       assert item.quantity == 2
       assert item.price == 29.99
       
       item_dict = item.to_dict()
       assert item_dict['subtotal'] == 59.98
   
   def test_shopping_cart_operations():
       """Test ShoppingCart methods."""
       cart = ShoppingCart()
       
       # Add items
       cart.add_item('prod1', 'Product 1', 10.00, 2)
       cart.add_item('prod2', 'Product 2', 15.00, 1)
       
       assert cart.get_item_count() == 3
       assert cart.get_total() == 35.00
       
       # Update quantity
       cart.update_item_quantity('prod1', 3)
       assert cart.get_total() == 45.00
       
       # Remove item
       cart.remove_item('prod2')
       assert cart.get_item_count() == 3
       assert cart.get_total() == 30.00
   
   def test_add_to_cart_endpoint(client):
       """Test adding items to cart via API."""
       # First create a cart
       cart_response = client.post('/api/carts')
       cart_data = json.loads(cart_response.data)
       cart_id = cart_data['cart']['cart_id']
       
       # Get a product to add
       products_response = client.get('/api/products')
       products_data = json.loads(products_response.data)
       product_id = products_data['products'][0]['id']
       
       # Add product to cart
       add_response = client.post(f'/api/carts/{cart_id}/items',
           json={'product_id': product_id, 'quantity': 1})
       
       assert add_response.status_code == 200
       add_data = json.loads(add_response.data)
       assert len(add_data['cart']['items']) == 1
   
   def test_cart_stock_validation(client):
       """Test that cart validates product stock."""
       # Create cart
       cart_response = client.post('/api/carts')
       cart_data = json.loads(cart_response.data)
       cart_id = cart_data['cart']['cart_id']
       
       # Get a product
       products_response = client.get('/api/products')
       products_data = json.loads(products_response.data)
       product_id = products_data['products'][0]['id']
       
       # Try to add more than available stock
       add_response = client.post(f'/api/carts/{cart_id}/items',
           json={'product_id': product_id, 'quantity': 9999})
       
       assert add_response.status_code == 400
       error_data = json.loads(add_response.data)
       assert 'Insufficient stock' in error_data['error']
   ```

5. **Update .gitignore for cart data:**
   ```bash
   # Add to .gitignore
   carts.json
   ```

6. **Commit the feature:**
   ```bash
   git add .
   git commit -m "Add shopping cart functionality with comprehensive testing

   Features implemented:
   - CartItem and ShoppingCart classes with full functionality
   - Cart management with persistence
   - REST API endpoints for cart operations
   - Stock validation when adding items to cart
   - Comprehensive test suite for cart operations
   - Integration with existing product management system"
   ```

### Step 3: Create Pull Request

1. **Push feature branch and create PR:**
   ```bash
   git push origin feature/shopping-cart
   
   # Create pull request using GitHub CLI
   gh pr create --title "Add Shopping Cart Functionality" \
     --body "## Summary
   This PR adds comprehensive shopping cart functionality to the e-commerce API.
   
   ## Changes Made
   - ✅ Implemented `CartItem` and `ShoppingCart` classes
   - ✅ Added `CartManager` for cart persistence
   - ✅ Created REST API endpoints for cart operations
   - ✅ Added stock validation to prevent overselling
   - ✅ Comprehensive test suite with 95%+ coverage
   - ✅ Integration with existing product management
   
   ## API Endpoints Added
   - `POST /api/carts` - Create new cart
   - `GET /api/carts/{id}` - Get cart contents
   - `POST /api/carts/{id}/items` - Add item to cart
   - `PUT /api/carts/{id}/items/{product_id}` - Update item quantity
   - `DELETE /api/carts/{id}/items/{product_id}` - Remove item from cart
   - `DELETE /api/carts/{id}` - Clear cart
   
   ## Testing
   All tests pass including:
   - Unit tests for cart classes
   - Integration tests for API endpoints
   - Stock validation tests
   - Error handling tests
   
   ## Breaking Changes
   None - this is purely additive functionality.
   
   ## Performance Considerations
   - Cart data is persisted to JSON files
   - Memory usage scales with number of active carts
   - Consider implementing cart cleanup for abandoned carts
   
   ## Security Notes
   - No authentication required yet (will be added in future PR)
   - Cart IDs are UUIDs to prevent enumeration
   - Input validation on all endpoints"
   ```

### Step 4: Simulate Code Review Process

1. **Create a reviewer's clone and checkout the PR:**
   ```bash
   cd ..
   git clone git@github.com:yourusername/e-commerce-api.git reviewer-workspace
   cd reviewer-workspace
   
   # Fetch the PR branch
   git fetch origin feature/shopping-cart
   git checkout feature/shopping-cart
   ```

2. **Review the code and create feedback:**
   ```bash
   # Run tests to verify functionality
   pip install -r requirements.txt
   python -m pytest tests/ -v
   
   # Check code quality
   flake8 app.py cart.py --max-line-length=100
   black --check app.py cart.py
   
   # Test the API manually
   python app.py &
   SERVER_PID=$!
   
   # Test cart creation
   curl -X POST http://localhost:5000/api/carts
   
   # Kill server
   kill $SERVER_PID
   ```

3. **Add review comments using GitHub CLI:**
   ```bash
   # Add general review comment
   gh pr review --comment --body "## Code Review Comments

   Great work on implementing the shopping cart functionality! The code is well-structured and comprehensive. Here are some suggestions for improvement:

   ### Positive Aspects ✅
   - Excellent test coverage and comprehensive test cases
   - Good separation of concerns with separate cart.py module
   - Proper error handling and validation
   - Clear documentation and docstrings
   - Stock validation prevents overselling

   ### Suggestions for Improvement 🔧

   1. **Performance Optimization**: Consider implementing cart expiration to prevent memory leaks from abandoned carts
   2. **Error Logging**: Add logging for cart operations to help with debugging
   3. **Input Validation**: Add more robust input validation for negative quantities
   4. **Configuration**: Make cart persistence configurable (JSON vs database)
   5. **Documentation**: Add API documentation with example requests/responses

   ### Minor Issues 🔍
   - Consider adding cart creation timestamp to the API response
   - The cart total calculation could use Decimal for better precision with currency
   - Add rate limiting considerations for cart operations

   Overall, this is excellent work and ready to merge with minor improvements!"

   # Request specific changes
   gh pr review --request-changes --body "Please address the following issues before merging:

   1. **Critical**: Add input validation to prevent negative quantities in cart operations
   2. **Important**: Implement cart cleanup mechanism for abandoned carts  
   3. **Nice to have**: Add logging for cart operations"
   ```

### Step 5: Address Review Feedback

1. **Switch back to developer workspace and address feedback:**
   ```bash
   cd ../e-commerce-api
   git checkout feature/shopping-cart
   ```

2. **Implement requested improvements:**
   ```python
   # Update cart.py to address feedback:
   
   import logging
   from decimal import Decimal, getcontext
   
   # Configure decimal precision for currency calculations
   getcontext().prec = 28
   
   # Add logging configuration
   logging.basicConfig(level=logging.INFO)
   logger = logging.getLogger(__name__)
   
   class CartItem:
       """Individual item in shopping cart."""
       
       def __init__(self, product_id, product_name, price, quantity=1):
           if quantity < 0:
               raise ValueError("Quantity cannot be negative")
           
           self.product_id = product_id
           self.product_name = product_name
           self.price = Decimal(str(price))  # Use Decimal for precision
           self.quantity = int(quantity)
           self.added_at = datetime.now().isoformat()
           
           logger.info(f"Added item {product_name} (qty: {quantity}) to cart")
       
       def to_dict(self):
           """Convert cart item to dictionary."""
           return {
               'product_id': self.product_id,
               'product_name': self.product_name,
               'price': float(self.price),
               'quantity': self.quantity,
               'subtotal': float(self.price * self.quantity),
               'added_at': self.added_at
           }
       
       def update_quantity(self, quantity):
           """Update item quantity with validation."""
           if quantity < 0:
               raise ValueError("Quantity cannot be negative")
           self.quantity = int(quantity)
           logger.info(f"Updated {self.product_name} quantity to {quantity}")
   
   class ShoppingCart:
       """Shopping cart for managing customer purchases."""
       
       def __init__(self, cart_id=None):
           self.cart_id = cart_id or str(uuid.uuid4())
           self.items = {}
           self.created_at = datetime.now().isoformat()
           self.updated_at = datetime.now().isoformat()
           self.expires_at = (datetime.now() + timedelta(hours=24)).isoformat()  # 24 hour expiry
           
           logger.info(f"Created cart {self.cart_id}")
       
       def add_item(self, product_id, product_name, price, quantity=1):
           """Add item to cart or update quantity if exists."""
           if quantity <= 0:
               raise ValueError("Quantity must be positive")
           
           if product_id in self.items:
               old_quantity = self.items[product_id].quantity
               self.items[product_id].quantity += quantity
               logger.info(f"Updated cart {self.cart_id}: {product_name} quantity {old_quantity} -> {self.items[product_id].quantity}")
           else:
               self.items[product_id] = CartItem(product_id, product_name, price, quantity)
               logger.info(f"Added to cart {self.cart_id}: {product_name} (qty: {quantity})")
           
           self.updated_at = datetime.now().isoformat()
       
       def is_expired(self):
           """Check if cart has expired."""
           return datetime.now() > datetime.fromisoformat(self.expires_at.replace('Z', '+00:00'))
       
       def extend_expiry(self):
           """Extend cart expiry by 24 hours."""
           self.expires_at = (datetime.now() + timedelta(hours=24)).isoformat()
           self.updated_at = datetime.now().isoformat()
       
       def get_total(self):
           """Calculate total price of cart using Decimal for precision."""
           total = sum(Decimal(str(item.price)) * item.quantity for item in self.items.values())
           return float(total)
       
       def to_dict(self):
           """Convert cart to dictionary."""
           return {
               'cart_id': self.cart_id,
               'items': [item.to_dict() for item in self.items.values()],
               'total': self.get_total(),
               'item_count': self.get_item_count(),
               'created_at': self.created_at,
               'updated_at': self.updated_at,
               'expires_at': self.expires_at
           }
   
   class CartManager:
       """Manage multiple shopping carts with cleanup."""
       
       def __init__(self):
           self.carts = {}
           self.load_carts()
           self.cleanup_expired_carts()
       
       def cleanup_expired_carts(self):
           """Remove expired carts."""
           expired_carts = [cart_id for cart_id, cart in self.carts.items() if cart.is_expired()]
           for cart_id in expired_carts:
               del self.carts[cart_id]
               logger.info(f"Cleaned up expired cart {cart_id}")
           
           if expired_carts:
               self.save_carts()
       
       def create_cart(self):
           """Create a new shopping cart."""
           self.cleanup_expired_carts()  # Clean up before creating new cart
           cart = ShoppingCart()
           self.carts[cart.cart_id] = cart
           self.save_carts()
           return cart
       
       def get_cart(self, cart_id):
           """Get cart by ID, extending expiry if accessed."""
           cart = self.carts.get(cart_id)
           if cart and not cart.is_expired():
               cart.extend_expiry()  # Extend expiry on access
               return cart
           elif cart and cart.is_expired():
               # Remove expired cart
               del self.carts[cart_id]
               self.save_carts()
               logger.info(f"Removed expired cart {cart_id}")
           return None
   ```

3. **Add input validation to API endpoints:**
   ```python
   # Update app.py endpoints with better validation:
   
   @app.route('/api/carts/<cart_id>/items', methods=['POST'])
   def add_to_cart(cart_id):
       """Add item to cart with improved validation."""
       try:
           cart = cart_manager.get_cart(cart_id)
           if not cart:
               return jsonify({'error': 'Cart not found or expired'}), 404
           
           data = request.get_json()
           if not data:
               return jsonify({'error': 'Request body required'}), 400
           
           product_id = data.get('product_id')
           quantity = data.get('quantity', 1)
           
           # Validate inputs
           if not product_id:
               return jsonify({'error': 'product_id is required'}), 400
           
           try:
               quantity = int(quantity)
               if quantity <= 0:
                   return jsonify({'error': 'Quantity must be positive'}), 400
           except (ValueError, TypeError):
               return jsonify({'error': 'Quantity must be a positive integer'}), 400
           
           # Verify product exists
           product = product_manager.get_product(product_id)
           if not product:
               return jsonify({'error': 'Product not found'}), 404
           
           # Check stock availability
           if product['stock'] < quantity:
               return jsonify({
                   'error': 'Insufficient stock',
                   'available_stock': product['stock'],
                   'requested_quantity': quantity
               }), 400
           
           cart.add_item(product_id, product['name'], product['price'], quantity)
           cart_manager.save_carts()
           
           return jsonify({
               'message': 'Item added to cart successfully',
               'cart': cart.to_dict()
           })
           
       except ValueError as e:
           return jsonify({'error': str(e)}), 400
       except Exception as e:
           logger.error(f"Error adding item to cart: {str(e)}")
           return jsonify({'error': 'Internal server error'}), 500
   ```

4. **Add tests for new validation:**
   ```python
   # Add to tests/test_cart.py:
   
   def test_negative_quantity_validation(client):
       """Test that negative quantities are rejected."""
       cart_response = client.post('/api/carts')
       cart_data = json.loads(cart_response.data)
       cart_id = cart_data['cart']['cart_id']
       
       products_response = client.get('/api/products')
       products_data = json.loads(products_response.data)
       product_id = products_data['products'][0]['id']
       
       # Try to add negative quantity
       add_response = client.post(f'/api/carts/{cart_id}/items',
           json={'product_id': product_id, 'quantity': -1})
       
       assert add_response.status_code == 400
       error_data = json.loads(add_response.data)
       assert 'positive' in error_data['error']
   
   def test_cart_expiry():
       """Test cart expiry functionality."""
       from cart import ShoppingCart
       from datetime import datetime, timedelta
       
       cart = ShoppingCart()
       assert not cart.is_expired()
       
       # Manually set expiry to past
       cart.expires_at = (datetime.now() - timedelta(hours=1)).isoformat()
       assert cart.is_expired()
   
   def test_decimal_precision():
       """Test that cart calculations use proper decimal precision."""
       from cart import CartItem
       
       item = CartItem('test', 'Test Item', '29.99', 3)
       subtotal = item.to_dict()['subtotal']
       assert subtotal == 89.97  # Should be precise
   ```

5. **Commit the improvements:**
   ```bash
   git add .
   git commit -m "Address code review feedback

   Improvements made:
   - ✅ Add input validation for negative quantities with detailed error messages
   - ✅ Implement cart expiry mechanism (24 hours) with automatic cleanup
   - ✅ Add comprehensive logging for all cart operations
   - ✅ Use Decimal for currency calculations to ensure precision
   - ✅ Add cart expiry information to API responses
   - ✅ Extend cart expiry on access to keep active carts alive
   - ✅ Add tests for new validation and expiry functionality
   - ✅ Improve error handling with specific error messages
   
   These changes address all the feedback from the code review while
   maintaining backward compatibility and improving the robustness
   of the cart system."
   
   git push origin feature/shopping-cart
   ```

### Step 6: Final Review and Merge

1. **Update PR with changes:**
   ```bash
   gh pr comment --body "## 🔧 Addressed Review Feedback

   Thank you for the thorough review! I've implemented all the suggested improvements:

   ### ✅ Issues Addressed

   1. **Input Validation**: Added comprehensive validation for negative quantities with specific error messages
   2. **Cart Cleanup**: Implemented automatic cart expiry (24 hours) with cleanup mechanism
   3. **Logging**: Added detailed logging for all cart operations for better debugging
   4. **Currency Precision**: Switched to Decimal for all price calculations to ensure accuracy
   5. **Error Handling**: Improved error messages with more context

   ### 🆕 Additional Improvements

   - Cart expiry is extended on access to keep active carts alive
   - Added expiry timestamp to cart API responses
   - Comprehensive test coverage for new validation and expiry features
   - Better error categorization (400 vs 500 errors)

   ### 🧪 Testing

   All tests pass including new tests for:
   - Negative quantity validation
   - Cart expiry functionality  
   - Decimal precision in calculations
   - Error handling scenarios

   The code is now ready for merge! 🚀"
   ```

2. **Approve and merge the PR:**
   ```bash
   # Final review approval
   gh pr review --approve --body "## ✅ LGTM - Ready to Merge!

   Excellent work addressing all the feedback! The improvements make this code production-ready:

   - Input validation is comprehensive and user-friendly
   - Cart cleanup prevents memory leaks and improves performance
   - Logging will be invaluable for debugging in production
   - Decimal precision ensures accurate financial calculations
   - Test coverage remains excellent

   This is a high-quality implementation that follows best practices. Approved for merge! 🎉"

   # Merge the PR
   gh pr merge --squash --delete-branch
   ```

### Step 7: Post-Merge Workflow

1. **Update local repository:**
   ```bash
   git checkout main
   git pull origin main
   
   # Verify the merge
   git log --oneline -5
   ```

2. **Create follow-up PR for documentation:**
   ```bash
   git checkout -b docs/api-documentation
   ```

3. **Add API documentation:**
   ```markdown
   # API Documentation

   ## Shopping Cart API

   ### Create Cart
   ```http
   POST /api/carts
   ```

   **Response:**
   ```json
   {
     "message": "Cart created successfully",
     "cart": {
       "cart_id": "uuid-string",
       "items": [],
       "total": 0,
       "item_count": 0,
       "created_at": "2024-01-15T10:00:00",
       "updated_at": "2024-01-15T10:00:00",
       "expires_at": "2024-01-16T10:00:00"
     }
   }
   ```

   ### Add Item to Cart
   ```http
   POST /api/carts/{cart_id}/items
   Content-Type: application/json

   {
     "product_id": "string",
     "quantity": 1
   }
   ```

   **Response:**
   ```json
   {
     "message": "Item added to cart successfully",
     "cart": {
       "cart_id": "uuid-string",
       "items": [
         {
           "product_id": "string",
           "product_name": "Product Name",
           "price": 29.99,
           "quantity": 1,
           "subtotal": 29.99,
           "added_at": "2024-01-15T10:00:00"
         }
       ],
       "total": 29.99,
       "item_count": 1,
       "created_at": "2024-01-15T10:00:00",
       "updated_at": "2024-01-15T10:00:00",
       "expires_at": "2024-01-16T10:00:00"
     }
   }
   ```

   ### Error Responses

   **400 Bad Request:**
   ```json
   {
     "error": "Quantity must be positive"
   }
   ```

   **404 Not Found:**
   ```json
   {
     "error": "Cart not found or expired"
   }
   ```

   **400 Insufficient Stock:**
   ```json
   {
     "error": "Insufficient stock",
     "available_stock": 5,
     "requested_quantity": 10
   }
   ```
   ```

4. **Quick documentation PR:**
   ```bash
   echo "# Shopping Cart API Documentation..." > docs/cart-api.md
   git add docs/
   git commit -m "Add comprehensive API documentation for shopping cart endpoints"
   git push origin docs/api-documentation
   
   gh pr create --title "Add Shopping Cart API Documentation" \
     --body "Adds comprehensive API documentation for the shopping cart functionality merged in the previous PR."
   
   gh pr merge --squash --delete-branch
   ```

## Verification Steps

1. **Test the complete workflow:**
   ```bash
   python app.py
   # Test all cart functionality works correctly
   ```

2. **Verify PR history:**
   ```bash
   gh pr list --state closed
   # Should show both PRs merged
   ```

3. **Check final code quality:**
   ```bash
   python -m pytest tests/ -v --coverage=.
   flake8 . --max-line-length=100
   black --check .
   ```

## Expected Results

After completing this exercise, you should have:

- ✅ Comprehensive understanding of GitHub pull request workflow
- ✅ Experience with code review processes and feedback cycles
- ✅ Knowledge of automated CI/CD integration with PRs
- ✅ Skills in addressing review feedback professionally
- ✅ Working e-commerce API with shopping cart functionality
- ✅ Complete documentation and testing practices
- ✅ Understanding of collaborative development best practices

## Pull Request Best Practices

### Creating Effective PRs
1. **Clear Titles**: Use descriptive titles that explain the change
2. **Detailed Descriptions**: Include summary, changes, testing notes
3. **Small Scope**: Keep PRs focused on single features or fixes
4. **Screenshots**: Include visual changes where applicable
5. **Breaking Changes**: Clearly document any breaking changes

### Code Review Guidelines
1. **Be Constructive**: Provide helpful, specific feedback
2. **Be Respectful**: Use positive language and suggest improvements
3. **Test Thoroughly**: Review functionality, not just code style
4. **Consider Performance**: Look for potential performance issues
5. **Security Review**: Check for security vulnerabilities

### Responding to Feedback
1. **Ask Questions**: Clarify feedback you don't understand
2. **Make Changes**: Address all valid concerns
3. **Explain Decisions**: Document why you chose specific approaches
4. **Update Documentation**: Keep docs in sync with code changes
5. **Re-request Review**: Let reviewers know when you've addressed feedback

## Common PR Issues and Solutions

### Issue: PR too large to review effectively
**Solution**: Break into smaller, focused PRs with logical boundaries

### Issue: Merge conflicts during review
**Solution**: Regularly sync with main branch and resolve conflicts early

### Issue: Failing CI checks
**Solution**: Run tests locally before pushing, fix issues promptly

### Issue: Unclear PR descriptions
**Solution**: Use PR templates and provide comprehensive context

## Extension Challenges

1. **PR Templates**: Create custom PR templates for your repository
2. **Automated Testing**: Set up comprehensive CI/CD pipelines
3. **Code Coverage**: Implement code coverage reporting on PRs
4. **Security Scanning**: Add automated security vulnerability scanning
5. **Performance Testing**: Include performance regression testing

## Assessment Checklist

- [ ] Can create clear, well-documented pull requests
- [ ] Understands code review processes and best practices
- [ ] Can provide constructive feedback on others' code
- [ ] Knows how to address review feedback professionally
- [ ] Can handle merge conflicts during PR lifecycle
- [ ] Understands automated testing integration with PRs
- [ ] Has experience with complete PR workflow from creation to merge
- [ ] Can maintain code quality throughout review cycles