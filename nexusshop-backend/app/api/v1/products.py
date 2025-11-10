"""
Product API endpoints
"""
from flask import Blueprint, request
from marshmallow import ValidationError
from app.services.product_service import product_service
from app.schemas.product_schema import (
    product_create_schema,
    product_update_schema,
    product_query_schema
)
from app.utils import (
    success_response,
    error_response,
    paginated_response,
    is_valid_objectid
)

# Create blueprint
products_bp = Blueprint('products', __name__, url_prefix='/api/v1/products')


@products_bp.route('', methods=['GET'])
def list_products():
    """
    GET /api/v1/products
    List products with filters, pagination, and sorting
    
    Query Parameters:
    - page: Page number (default: 1)
    - limit: Items per page (default: 20, max: 100)
    - category_id: Filter by category ID
    - status: Filter by status (draft, active, archived)
    - featured: Filter featured products (true/false)
    - brand: Filter by brand
    - min_price: Minimum price
    - max_price: Maximum price
    - search: Full-text search
    - sort_by: Sort field (created_at, price, name, ratings.average)
    - sort_order: Sort order (asc, desc)
    """
    try:
        # Validate query parameters
        query_params = product_query_schema.load(request.args)
        
        # Extract pagination and sorting
        page = query_params.pop('page', 1)
        limit = query_params.pop('limit', 20)
        sort_by = query_params.pop('sort_by', 'created_at')
        sort_order = query_params.pop('sort_order', 'desc')
        
        # Get products
        products, total = product_service.get_products(
            filters=query_params,
            page=page,
            limit=limit,
            sort_by=sort_by,
            sort_order=sort_order
        )
        
        return paginated_response(
            data=products,
            page=page,
            limit=limit,
            total=total,
            message="Products retrieved successfully"
        )
        
    except ValidationError as e:
        return error_response(
            message="Validation error",
            code="VALIDATION_ERROR",
            details=e.messages,
            status_code=400
        )
    except Exception as e:
        return error_response(
            message="Failed to retrieve products",
            code="SERVER_ERROR",
            details=str(e),
            status_code=500
        )


@products_bp.route('/<product_id>', methods=['GET'])
def get_product(product_id):
    """
    GET /api/v1/products/:id
    Get a single product by ID
    """
    try:
        # Validate ObjectId
        if not is_valid_objectid(product_id):
            return error_response(
                message="Invalid product ID",
                code="INVALID_ID",
                status_code=400
            )
        
        # Get product
        product = product_service.get_product_by_id(product_id)
        
        if not product:
            return error_response(
                message="Product not found",
                code="NOT_FOUND",
                status_code=404
            )
        
        return success_response(
            data=product,
            message="Product retrieved successfully"
        )
        
    except Exception as e:
        return error_response(
            message="Failed to retrieve product",
            code="SERVER_ERROR",
            details=str(e),
            status_code=500
        )


@products_bp.route('', methods=['POST'])
def create_product():
    """
    POST /api/v1/products
    Create a new product
    
    Required: Admin authentication (to be implemented)
    """
    try:
        # Validate request data
        product_data = product_create_schema.load(request.json)
        
        # Create product
        product = product_service.create_product(product_data)
        
        return success_response(
            data=product,
            message="Product created successfully",
            status_code=201
        )
        
    except ValidationError as e:
        return error_response(
            message="Validation error",
            code="VALIDATION_ERROR",
            details=e.messages,
            status_code=400
        )
    except ValueError as e:
        return error_response(
            message=str(e),
            code="DUPLICATE_ERROR",
            status_code=409
        )
    except Exception as e:
        return error_response(
            message="Failed to create product",
            code="SERVER_ERROR",
            details=str(e),
            status_code=500
        )


@products_bp.route('/<product_id>', methods=['PUT'])
def update_product(product_id):
    """
    PUT /api/v1/products/:id
    Update a product
    
    Required: Admin authentication (to be implemented)
    """
    try:
        # Validate ObjectId
        if not is_valid_objectid(product_id):
            return error_response(
                message="Invalid product ID",
                code="INVALID_ID",
                status_code=400
            )
        
        # Validate request data
        update_data = product_update_schema.load(request.json)
        
        # Update product
        product = product_service.update_product(product_id, update_data)
        
        if not product:
            return error_response(
                message="Product not found",
                code="NOT_FOUND",
                status_code=404
            )
        
        return success_response(
            data=product,
            message="Product updated successfully"
        )
        
    except ValidationError as e:
        return error_response(
            message="Validation error",
            code="VALIDATION_ERROR",
            details=e.messages,
            status_code=400
        )
    except ValueError as e:
        return error_response(
            message=str(e),
            code="DUPLICATE_ERROR",
            status_code=409
        )
    except Exception as e:
        return error_response(
            message="Failed to update product",
            code="SERVER_ERROR",
            details=str(e),
            status_code=500
        )


@products_bp.route('/<product_id>', methods=['DELETE'])
def delete_product(product_id):
    """
    DELETE /api/v1/products/:id
    Delete a product (soft delete - archives the product)
    
    Required: Admin authentication (to be implemented)
    """
    try:
        # Validate ObjectId
        if not is_valid_objectid(product_id):
            return error_response(
                message="Invalid product ID",
                code="INVALID_ID",
                status_code=400
            )
        
        # Delete product
        success = product_service.delete_product(product_id)
        
        if not success:
            return error_response(
                message="Product not found",
                code="NOT_FOUND",
                status_code=404
            )
        
        return success_response(
            message="Product deleted successfully"
        )
        
    except Exception as e:
        return error_response(
            message="Failed to delete product",
            code="SERVER_ERROR",
            details=str(e),
            status_code=500
        )


@products_bp.route('/slug/<slug>', methods=['GET'])
def get_product_by_slug(slug):
    """
    GET /api/v1/products/slug/:slug
    Get a product by slug
    """
    try:
        product = product_service.get_product_by_slug(slug)
        
        if not product:
            return error_response(
                message="Product not found",
                code="NOT_FOUND",
                status_code=404
            )
        
        return success_response(
            data=product,
            message="Product retrieved successfully"
        )
        
    except Exception as e:
        return error_response(
            message="Failed to retrieve product",
            code="SERVER_ERROR",
            details=str(e),
            status_code=500
        )


@products_bp.route('/featured', methods=['GET'])
def get_featured_products():
    """
    GET /api/v1/products/featured
    Get featured products
    
    Query Parameters:
    - limit: Number of products (default: 10)
    """
    try:
        limit = int(request.args.get('limit', 10))
        limit = min(max(1, limit), 50)  # Between 1 and 50
        
        products = product_service.get_featured_products(limit=limit)
        
        return success_response(
            data=products,
            message="Featured products retrieved successfully"
        )
        
    except Exception as e:
        return error_response(
            message="Failed to retrieve featured products",
            code="SERVER_ERROR",
            details=str(e),
            status_code=500
        )


@products_bp.route('/search', methods=['GET'])
def search_products():
    """
    GET /api/v1/products/search
    Full-text search for products
    
    Query Parameters:
    - q: Search query (required)
    - page: Page number (default: 1)
    - limit: Items per page (default: 20)
    """
    try:
        search_query = request.args.get('q', '').strip()
        
        if not search_query:
            return error_response(
                message="Search query is required",
                code="MISSING_PARAMETER",
                status_code=400
            )
        
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 20))
        
        # Validate pagination
        page = max(1, page)
        limit = min(max(1, limit), 100)
        
        products, total = product_service.search_products(
            search_term=search_query,
            page=page,
            limit=limit
        )
        
        return paginated_response(
            data=products,
            page=page,
            limit=limit,
            total=total,
            message="Search results retrieved successfully"
        )
        
    except Exception as e:
        return error_response(
            message="Search failed",
            code="SERVER_ERROR",
            details=str(e),
            status_code=500
        )


@products_bp.route('/category/<category_id>', methods=['GET'])
def get_products_by_category(category_id):
    """
    GET /api/v1/products/category/:category_id
    Get products by category
    
    Query Parameters:
    - page: Page number (default: 1)
    - limit: Items per page (default: 20)
    """
    try:
        # Validate ObjectId
        if not is_valid_objectid(category_id):
            return error_response(
                message="Invalid category ID",
                code="INVALID_ID",
                status_code=400
            )
        
        page = int(request.args.get('page', 1))
        limit = int(request.args.get('limit', 20))
        
        # Validate pagination
        page = max(1, page)
        limit = min(max(1, limit), 100)
        
        products, total = product_service.get_products_by_category(
            category_id=category_id,
            page=page,
            limit=limit
        )
        
        return paginated_response(
            data=products,
            page=page,
            limit=limit,
            total=total,
            message="Products retrieved successfully"
        )
        
    except Exception as e:
        return error_response(
            message="Failed to retrieve products",
            code="SERVER_ERROR",
            details=str(e),
            status_code=500
        )


# Error handlers for this blueprint
@products_bp.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return error_response(
        message="Resource not found",
        code="NOT_FOUND",
        status_code=404
    )


@products_bp.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return error_response(
        message="Internal server error",
        code="SERVER_ERROR",
        status_code=500
    )
