"""
MongoDB database connection
"""
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
import logging

logger = logging.getLogger(__name__)


class Database:
    """MongoDB database wrapper"""
    
    def __init__(self):
        self.client = None
        self.db = None
    
    def init_app(self, app):
        """Initialize database connection"""
        try:
            mongodb_uri = app.config['MONGODB_URI']
            db_name = app.config['MONGODB_DB_NAME']
            
            self.client = MongoClient(
                mongodb_uri,
                serverSelectionTimeoutMS=5000,
                connectTimeoutMS=10000
            )
            
            # Test connection
            self.client.admin.command('ping')
            
            self.db = self.client[db_name]
            
            # Create indexes
            self._create_indexes()
            
            logger.info(f"Successfully connected to MongoDB: {db_name}")
            
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            logger.error(f"Failed to connect to MongoDB: {str(e)}")
            raise
    
    def _create_indexes(self):
        """Create database indexes"""
        try:
            # Users indexes
            self.db.users.create_index('email', unique=True)
            self.db.users.create_index('created_at')
            
            # Products indexes
            self.db.products.create_index('slug', unique=True)
            self.db.products.create_index([('name', 'text'), ('description', 'text')])
            self.db.products.create_index([('category_id', 1), ('status', 1)])
            self.db.products.create_index('ratings.average')
            self.db.products.create_index('price')
            self.db.products.create_index('created_at')
            
            # Orders indexes
            self.db.orders.create_index('order_number', unique=True)
            self.db.orders.create_index([('user_id', 1), ('created_at', -1)])
            self.db.orders.create_index([('status', 1), ('created_at', -1)])
            
            # Carts indexes
            self.db.carts.create_index('user_id', unique=True)
            self.db.carts.create_index('expires_at', expireAfterSeconds=0)
            
            # Reviews indexes
            self.db.reviews.create_index([('product_id', 1), ('created_at', -1)])
            self.db.reviews.create_index('user_id')
            
            # Categories indexes
            self.db.categories.create_index('slug', unique=True)
            self.db.categories.create_index('parent_id')
            
            logger.info("Database indexes created successfully")
            
        except Exception as e:
            logger.warning(f"Error creating indexes: {str(e)}")
    
    def get_db(self):
        """Get database instance"""
        return self.db
    
    def close(self):
        """Close database connection"""
        if self.client:
            self.client.close()
            logger.info("MongoDB connection closed")


# Global database instance
db_instance = Database()
