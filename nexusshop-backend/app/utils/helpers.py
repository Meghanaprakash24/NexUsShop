"""
Utility helper functions
"""
from datetime import datetime
from bson import ObjectId
from flask import jsonify


def success_response(data=None, message="Success", status_code=200):
    """
    Generate success response
    
    Args:
        data: Response data
        message: Success message
        status_code: HTTP status code
    
    Returns:
        Flask response with JSON
    """
    response = {
        "success": True,
        "message": message,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    
    if data is not None:
        response["data"] = data
    
    return jsonify(response), status_code


def error_response(message="Error occurred", code="ERROR", details=None, status_code=400):
    """
    Generate error response
    
    Args:
        message: Error message
        code: Error code
        details: Additional error details
        status_code: HTTP status code
    
    Returns:
        Flask response with JSON
    """
    response = {
        "success": False,
        "error": {
            "code": code,
            "message": message
        },
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    
    if details:
        response["error"]["details"] = details
    
    return jsonify(response), status_code


def paginated_response(data, page, limit, total, message="Success"):
    """
    Generate paginated response
    
    Args:
        data: List of items
        page: Current page number
        limit: Items per page
        total: Total number of items
        message: Success message
    
    Returns:
        Flask response with JSON
    """
    import math
    
    response = {
        "success": True,
        "message": message,
        "data": data,
        "pagination": {
            "page": page,
            "limit": limit,
            "total": total,
            "pages": math.ceil(total / limit) if limit > 0 else 0
        },
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    
    return jsonify(response), 200


def serialize_objectid(obj):
    """
    Convert MongoDB ObjectId to string recursively
    
    Args:
        obj: Object to serialize
    
    Returns:
        Serialized object
    """
    if isinstance(obj, ObjectId):
        return str(obj)
    elif isinstance(obj, dict):
        return {key: serialize_objectid(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [serialize_objectid(item) for item in obj]
    elif isinstance(obj, datetime):
        return obj.isoformat() + "Z"
    return obj


def get_pagination_params(request, default_page=1, default_limit=20, max_limit=100):
    """
    Extract and validate pagination parameters from request
    
    Args:
        request: Flask request object
        default_page: Default page number
        default_limit: Default items per page
        max_limit: Maximum items per page
    
    Returns:
        Tuple of (page, limit, skip)
    """
    try:
        page = int(request.args.get('page', default_page))
        limit = int(request.args.get('limit', default_limit))
        
        # Validate
        page = max(1, page)
        limit = min(max(1, limit), max_limit)
        
        skip = (page - 1) * limit
        
        return page, limit, skip
        
    except ValueError:
        return default_page, default_limit, 0


def is_valid_objectid(id_string):
    """
    Check if string is a valid MongoDB ObjectId
    
    Args:
        id_string: String to validate
    
    Returns:
        Boolean
    """
    try:
        ObjectId(id_string)
        return True
    except:
        return False
