"""
Product service - Business logic layer
"""
from bson import ObjectId
from pymongo.errors import DuplicateKeyError
from app.database import db_instance
from app.models.product import Product


class ProductService:
    """Product business logic"""
    
    def __init__(self):
        self._db = None
        self._collection = None
    
    @property
    def db(self):
        """Lazy database initialization"""
        if self._db is None:
            self._db = db_instance.get_db()
        return self._db
    
    @property
    def collection(self):
        """Lazy collection initialization"""
        if self._collection is None:
            self._collection = self.db[Product.COLLECTION]
        return self._collection
    
    def create_product(self, product_data):
        """
        Create a new product
        
        Args:
            product_data: Validated product data
        
        Returns:
            Created product document or None
        
        Raises:
            ValueError: If product with same slug exists
        """
        try:
            document = Product.create_document(product_data)
            result = self.collection.insert_one(document)
            
            # Fetch and return created product
            created_product = self.collection.find_one({'_id': result.inserted_id})
            return Product.serialize(created_product)
            
        except DuplicateKeyError as e:
            if 'slug' in str(e):
                raise ValueError(f"Product with slug '{document.get('slug')}' already exists")
            elif 'sku' in str(e):
                raise ValueError(f"Product with SKU '{document.get('sku')}' already exists")
            raise ValueError("Duplicate product data")
    
    def get_product_by_id(self, product_id):
        """
        Get product by ID
        
        Args:
            product_id: Product ID string
        
        Returns:
            Product document or None
        """
        try:
            product = self.collection.find_one({'_id': ObjectId(product_id)})
            return Product.serialize(product) if product else None
        except Exception:
            return None
    
    def get_product_by_slug(self, slug):
        """
        Get product by slug
        
        Args:
            slug: Product slug
        
        Returns:
            Product document or None
        """
        product = self.collection.find_one({'slug': slug})
        return Product.serialize(product) if product else None
    
    def get_products(self, filters=None, page=1, limit=20, sort_by='created_at', sort_order='desc'):
        """
        Get products with filters, pagination, and sorting
        
        Args:
            filters: Dictionary of filter conditions
            page: Page number (1-indexed)
            limit: Items per page
            sort_by: Field to sort by
            sort_order: 'asc' or 'desc'
        
        Returns:
            Tuple of (products list, total count)
        """
        query = self._build_query(filters or {})
        
        # Calculate skip
        skip = (page - 1) * limit
        
        # Sort direction
        sort_direction = -1 if sort_order == 'desc' else 1
        
        # Query products
        cursor = self.collection.find(query)\
            .sort(sort_by, sort_direction)\
            .skip(skip)\
            .limit(limit)
        
        products = list(cursor)
        total = self.collection.count_documents(query)
        
        return Product.serialize_many(products), total
    
    def update_product(self, product_id, update_data):
        """
        Update a product
        
        Args:
            product_id: Product ID string
            update_data: Validated update data
        
        Returns:
            Updated product document or None
        
        Raises:
            ValueError: If slug/SKU conflicts
        """
        try:
            update_doc = Product.update_document(update_data)
            
            result = self.collection.find_one_and_update(
                {'_id': ObjectId(product_id)},
                update_doc,
                return_document=True
            )
            
            return Product.serialize(result) if result else None
            
        except DuplicateKeyError as e:
            if 'slug' in str(e):
                raise ValueError(f"Product with slug already exists")
            elif 'sku' in str(e):
                raise ValueError(f"Product with SKU already exists")
            raise ValueError("Duplicate product data")
    
    def delete_product(self, product_id):
        """
        Delete a product (soft delete - set status to archived)
        
        Args:
            product_id: Product ID string
        
        Returns:
            Boolean indicating success
        """
        result = self.collection.update_one(
            {'_id': ObjectId(product_id)},
            {'$set': {'status': Product.STATUS_ARCHIVED}}
        )
        
        return result.modified_count > 0
    
    def hard_delete_product(self, product_id):
        """
        Permanently delete a product
        
        Args:
            product_id: Product ID string
        
        Returns:
            Boolean indicating success
        """
        result = self.collection.delete_one({'_id': ObjectId(product_id)})
        return result.deleted_count > 0
    
    def search_products(self, search_term, page=1, limit=20):
        """
        Full-text search for products
        
        Args:
            search_term: Search query string
            page: Page number
            limit: Items per page
        
        Returns:
            Tuple of (products list, total count)
        """
        query = {'$text': {'$search': search_term}}
        
        skip = (page - 1) * limit
        
        cursor = self.collection.find(query)\
            .skip(skip)\
            .limit(limit)
        
        products = list(cursor)
        total = self.collection.count_documents(query)
        
        return Product.serialize_many(products), total
    
    def get_featured_products(self, limit=10):
        """
        Get featured products
        
        Args:
            limit: Number of products to return
        
        Returns:
            List of featured products
        """
        cursor = self.collection.find({
            'featured': True,
            'status': Product.STATUS_ACTIVE
        }).limit(limit)
        
        return Product.serialize_many(list(cursor))
    
    def get_products_by_category(self, category_id, page=1, limit=20):
        """
        Get products by category
        
        Args:
            category_id: Category ID string
            page: Page number
            limit: Items per page
        
        Returns:
            Tuple of (products list, total count)
        """
        query = {
            'category_id': ObjectId(category_id),
            'status': Product.STATUS_ACTIVE
        }
        
        skip = (page - 1) * limit
        
        cursor = self.collection.find(query)\
            .sort('created_at', -1)\
            .skip(skip)\
            .limit(limit)
        
        products = list(cursor)
        total = self.collection.count_documents(query)
        
        return Product.serialize_many(products), total
    
    def update_inventory(self, product_id, quantity_change):
        """
        Update product inventory
        
        Args:
            product_id: Product ID string
            quantity_change: Integer (positive to add, negative to subtract)
        
        Returns:
            Updated product or None
        """
        result = self.collection.find_one_and_update(
            {'_id': ObjectId(product_id)},
            {'$inc': {'inventory.quantity': quantity_change}},
            return_document=True
        )
        
        return Product.serialize(result) if result else None
    
    def _build_query(self, filters):
        """
        Build MongoDB query from filters
        
        Args:
            filters: Dictionary of filter parameters
        
        Returns:
            MongoDB query dictionary
        """
        query = {}
        
        # Category filter
        if filters.get('category_id'):
            try:
                query['category_id'] = ObjectId(filters['category_id'])
            except:
                pass
        
        # Status filter
        if filters.get('status'):
            query['status'] = filters['status']
        
        # Featured filter
        if filters.get('featured') is not None:
            query['featured'] = filters['featured']
        
        # Brand filter
        if filters.get('brand'):
            query['brand'] = {'$regex': filters['brand'], '$options': 'i'}
        
        # Price range filter
        if filters.get('min_price') is not None or filters.get('max_price') is not None:
            price_query = {}
            if filters.get('min_price') is not None:
                price_query['$gte'] = filters['min_price']
            if filters.get('max_price') is not None:
                price_query['$lte'] = filters['max_price']
            query['price'] = price_query
        
        # Text search
        if filters.get('search'):
            query['$text'] = {'$search': filters['search']}
        
        return query


# Singleton instance
product_service = ProductService()
