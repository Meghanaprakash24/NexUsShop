"""
Product model
"""
from datetime import datetime
from bson import ObjectId, Decimal128
from slugify import slugify


class Product:
    """Product model for MongoDB"""
    
    COLLECTION = 'products'
    
    STATUS_DRAFT = 'draft'
    STATUS_ACTIVE = 'active'
    STATUS_ARCHIVED = 'archived'
    
    VALID_STATUSES = [STATUS_DRAFT, STATUS_ACTIVE, STATUS_ARCHIVED]
    
    @staticmethod
    def create_document(data):
        """
        Create a product document for MongoDB
        
        Args:
            data: Dictionary with product data
        
        Returns:
            Dictionary representing the product document
        """
        now = datetime.utcnow()
        
        # Generate slug if not provided
        slug = data.get('slug')
        if not slug and data.get('name'):
            slug = slugify(data['name'])
        
        document = {
            'name': data.get('name'),
            'slug': slug,
            'description': data.get('description', ''),
            'short_description': data.get('short_description', ''),
            'price': Decimal128(str(data.get('price', 0))),
            'compare_at_price': Decimal128(str(data.get('compare_at_price', 0))) if data.get('compare_at_price') else None,
            'category_id': ObjectId(data['category_id']) if data.get('category_id') else None,
            'brand': data.get('brand', ''),
            'sku': data.get('sku', ''),
            'images': data.get('images', []),
            'variants': data.get('variants', []),
            'inventory': {
                'quantity': data.get('inventory', {}).get('quantity', 0),
                'track_inventory': data.get('inventory', {}).get('track_inventory', True),
                'allow_backorder': data.get('inventory', {}).get('allow_backorder', False)
            },
            'specifications': data.get('specifications', {}),
            'seo': {
                'title': data.get('seo', {}).get('title', data.get('name', '')),
                'description': data.get('seo', {}).get('description', data.get('short_description', '')),
                'keywords': data.get('seo', {}).get('keywords', [])
            },
            'ratings': {
                'average': 0,
                'count': 0
            },
            'status': data.get('status', Product.STATUS_DRAFT),
            'featured': data.get('featured', False),
            'created_at': now,
            'updated_at': now
        }
        
        return document
    
    @staticmethod
    def update_document(data):
        """
        Create update document for MongoDB
        
        Args:
            data: Dictionary with fields to update
        
        Returns:
            Dictionary with $set operations
        """
        update_fields = {}
        
        # Update allowed fields
        allowed_fields = [
            'name', 'description', 'short_description', 'brand',
            'sku', 'images', 'variants', 'specifications', 
            'status', 'featured'
        ]
        
        for field in allowed_fields:
            if field in data:
                update_fields[field] = data[field]
        
        # Handle nested fields
        if 'price' in data:
            update_fields['price'] = Decimal128(str(data['price']))
        
        if 'compare_at_price' in data:
            update_fields['compare_at_price'] = Decimal128(str(data['compare_at_price']))
        
        if 'category_id' in data:
            update_fields['category_id'] = ObjectId(data['category_id']) if data['category_id'] else None
        
        if 'inventory' in data:
            update_fields['inventory'] = {
                'quantity': data['inventory'].get('quantity', 0),
                'track_inventory': data['inventory'].get('track_inventory', True),
                'allow_backorder': data['inventory'].get('allow_backorder', False)
            }
        
        if 'seo' in data:
            update_fields['seo'] = data['seo']
        
        # Update slug if name changed
        if 'name' in data and 'slug' not in data:
            update_fields['slug'] = slugify(data['name'])
        
        # Always update timestamp
        update_fields['updated_at'] = datetime.utcnow()
        
        return {'$set': update_fields}
    
    @staticmethod
    def serialize(document):
        """
        Serialize MongoDB document to JSON-friendly format
        
        Args:
            document: MongoDB document
        
        Returns:
            Dictionary with serialized data
        """
        if not document:
            return None
        
        # Convert ObjectId and Decimal128 to strings
        serialized = {
            'id': str(document['_id']),
            'name': document.get('name'),
            'slug': document.get('slug'),
            'description': document.get('description'),
            'short_description': document.get('short_description'),
            'price': float(document.get('price', Decimal128('0')).to_decimal()),
            'compare_at_price': float(document.get('compare_at_price').to_decimal()) if document.get('compare_at_price') else None,
            'category_id': str(document['category_id']) if document.get('category_id') else None,
            'brand': document.get('brand'),
            'sku': document.get('sku'),
            'images': document.get('images', []),
            'variants': document.get('variants', []),
            'inventory': document.get('inventory', {}),
            'specifications': document.get('specifications', {}),
            'seo': document.get('seo', {}),
            'ratings': document.get('ratings', {'average': 0, 'count': 0}),
            'status': document.get('status'),
            'featured': document.get('featured', False),
            'created_at': document.get('created_at').isoformat() + 'Z' if document.get('created_at') else None,
            'updated_at': document.get('updated_at').isoformat() + 'Z' if document.get('updated_at') else None
        }
        
        return serialized
    
    @staticmethod
    def serialize_many(documents):
        """
        Serialize multiple MongoDB documents
        
        Args:
            documents: List of MongoDB documents
        
        Returns:
            List of serialized documents
        """
        return [Product.serialize(doc) for doc in documents]
