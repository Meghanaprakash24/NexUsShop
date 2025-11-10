"""
Cart model
"""
from datetime import datetime, timedelta
from bson import ObjectId, Decimal128


class Cart:
    """Cart model for MongoDB"""
    
    COLLECTION = 'carts'
    
    # Cart expires after 30 days of inactivity
    EXPIRY_DAYS = 30
    
    @staticmethod
    def create_document(session_id, items=None):
        """
        Create a cart document for MongoDB
        
        Args:
            session_id: Unique session identifier from cookie
            items: List of cart items
        
        Returns:
            Dictionary representing the cart document
        """
        now = datetime.utcnow()
        expires_at = now + timedelta(days=Cart.EXPIRY_DAYS)
        
        document = {
            'session_id': session_id,
            'user_id': None,  # Will be set when user logs in
            'items': items or [],
            'totals': {
                'subtotal': Decimal128('0'),
                'tax': Decimal128('0'),
                'shipping': Decimal128('0'),
                'total': Decimal128('0')
            },
            'expires_at': expires_at,
            'created_at': now,
            'updated_at': now
        }
        
        return document
    
    @staticmethod
    def add_item(cart, product_id, quantity=1, price=0):
        """
        Add or update item in cart
        
        Args:
            cart: Cart document
            product_id: Product ID
            quantity: Quantity to add
            price: Product price
        
        Returns:
            Updated cart items list
        """
        items = cart.get('items', [])
        
        # Check if item already exists
        item_found = False
        for item in items:
            if str(item['product_id']) == str(product_id):
                item['quantity'] += quantity
                item['updated_at'] = datetime.utcnow()
                item_found = True
                break
        
        # Add new item if not found
        if not item_found:
            items.append({
                'product_id': ObjectId(product_id),
                'quantity': quantity,
                'price': Decimal128(str(price)),
                'added_at': datetime.utcnow(),
                'updated_at': datetime.utcnow()
            })
        
        return items
    
    @staticmethod
    def update_item(cart, product_id, quantity):
        """
        Update item quantity in cart
        
        Args:
            cart: Cart document
            product_id: Product ID
            quantity: New quantity
        
        Returns:
            Updated cart items list
        """
        items = cart.get('items', [])
        
        for item in items:
            if str(item['product_id']) == str(product_id):
                if quantity <= 0:
                    items.remove(item)
                else:
                    item['quantity'] = quantity
                    item['updated_at'] = datetime.utcnow()
                break
        
        return items
    
    @staticmethod
    def remove_item(cart, product_id):
        """
        Remove item from cart
        
        Args:
            cart: Cart document
            product_id: Product ID
        
        Returns:
            Updated cart items list
        """
        items = cart.get('items', [])
        items = [item for item in items if str(item['product_id']) != str(product_id)]
        return items
    
    @staticmethod
    def calculate_totals(items_with_products):
        """
        Calculate cart totals
        
        Args:
            items_with_products: List of cart items with product details
        
        Returns:
            Dictionary with totals
        """
        subtotal = 0
        
        for item in items_with_products:
            if item.get('product'):
                price = item['product'].get('price', 0)
                quantity = item.get('quantity', 0)
                subtotal += price * quantity
        
        # Calculate tax (10% for example)
        tax = subtotal * 0.1
        
        # Calculate shipping (free over $100, otherwise $10)
        shipping = 0 if subtotal >= 100 else 10
        
        total = subtotal + tax + shipping
        
        return {
            'subtotal': round(subtotal, 2),
            'tax': round(tax, 2),
            'shipping': round(shipping, 2),
            'total': round(total, 2)
        }
    
    @staticmethod
    def serialize(document, items_with_products=None):
        """
        Serialize MongoDB document to JSON-friendly format
        
        Args:
            document: MongoDB cart document
            items_with_products: Optional list of items with product details
        
        Returns:
            Dictionary with serialized data
        """
        if not document:
            return None
        
        # Serialize items
        items = []
        for item in document.get('items', []):
            serialized_item = {
                'product_id': str(item['product_id']),
                'quantity': item.get('quantity', 0),
                'price': float(item.get('price', Decimal128('0')).to_decimal()),
                'added_at': item.get('added_at').isoformat() + 'Z' if item.get('added_at') else None,
                'updated_at': item.get('updated_at').isoformat() + 'Z' if item.get('updated_at') else None
            }
            
            # Add product details if available
            if items_with_products:
                for item_with_product in items_with_products:
                    if str(item_with_product.get('product_id')) == serialized_item['product_id']:
                        serialized_item['product'] = item_with_product.get('product')
                        break
            
            items.append(serialized_item)
        
        # Calculate totals if we have product details
        totals = document.get('totals', {})
        if items_with_products:
            calculated_totals = Cart.calculate_totals(items_with_products)
            totals = {
                'subtotal': calculated_totals['subtotal'],
                'tax': calculated_totals['tax'],
                'shipping': calculated_totals['shipping'],
                'total': calculated_totals['total']
            }
        else:
            totals = {
                'subtotal': float(totals.get('subtotal', Decimal128('0')).to_decimal()),
                'tax': float(totals.get('tax', Decimal128('0')).to_decimal()),
                'shipping': float(totals.get('shipping', Decimal128('0')).to_decimal()),
                'total': float(totals.get('total', Decimal128('0')).to_decimal())
            }
        
        serialized = {
            'id': str(document['_id']),
            'session_id': document.get('session_id'),
            'user_id': str(document['user_id']) if document.get('user_id') else None,
            'items': items,
            'item_count': sum(item['quantity'] for item in items),
            'totals': totals,
            'expires_at': document.get('expires_at').isoformat() + 'Z' if document.get('expires_at') else None,
            'created_at': document.get('created_at').isoformat() + 'Z' if document.get('created_at') else None,
            'updated_at': document.get('updated_at').isoformat() + 'Z' if document.get('updated_at') else None
        }
        
        return serialized
