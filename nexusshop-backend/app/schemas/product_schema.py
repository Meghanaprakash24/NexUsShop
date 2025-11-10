"""
Product Marshmallow schemas for validation and serialization
"""
from marshmallow import Schema, fields, validate, validates, ValidationError, EXCLUDE


class ImageSchema(Schema):
    """Image schema"""
    url = fields.Str(required=True)
    alt = fields.Str(allow_none=True)
    is_primary = fields.Bool(missing=False)


class VariantSchema(Schema):
    """Product variant schema"""
    name = fields.Str(required=True)
    values = fields.List(fields.Str(), required=True)


class InventorySchema(Schema):
    """Inventory schema"""
    quantity = fields.Int(missing=0, validate=validate.Range(min=0))
    track_inventory = fields.Bool(missing=True)
    allow_backorder = fields.Bool(missing=False)


class SEOSchema(Schema):
    """SEO schema"""
    title = fields.Str(allow_none=True)
    description = fields.Str(allow_none=True)
    keywords = fields.List(fields.Str(), missing=[])


class ProductCreateSchema(Schema):
    """Schema for creating a product"""
    
    class Meta:
        unknown = EXCLUDE
    
    name = fields.Str(required=True, validate=validate.Length(min=1, max=200))
    slug = fields.Str(validate=validate.Length(min=1, max=200))
    description = fields.Str(allow_none=True)
    short_description = fields.Str(allow_none=True)
    price = fields.Float(required=True, validate=validate.Range(min=0))
    compare_at_price = fields.Float(allow_none=True, validate=validate.Range(min=0))
    category_id = fields.Str(allow_none=True)
    brand = fields.Str(allow_none=True)
    sku = fields.Str(allow_none=True, validate=validate.Length(max=100))
    images = fields.List(fields.Nested(ImageSchema), missing=[])
    variants = fields.List(fields.Nested(VariantSchema), missing=[])
    inventory = fields.Nested(InventorySchema, missing={})
    specifications = fields.Dict(missing={})
    seo = fields.Nested(SEOSchema, missing={})
    status = fields.Str(
        missing='draft',
        validate=validate.OneOf(['draft', 'active', 'archived'])
    )
    featured = fields.Bool(missing=False)
    
    @validates('price')
    def validate_price(self, value):
        if value < 0:
            raise ValidationError('Price must be positive')
    
    @validates('compare_at_price')
    def validate_compare_at_price(self, value):
        if value is not None and value < 0:
            raise ValidationError('Compare at price must be positive')


class ProductUpdateSchema(Schema):
    """Schema for updating a product"""
    
    class Meta:
        unknown = EXCLUDE
    
    name = fields.Str(validate=validate.Length(min=1, max=200))
    slug = fields.Str(validate=validate.Length(min=1, max=200))
    description = fields.Str(allow_none=True)
    short_description = fields.Str(allow_none=True)
    price = fields.Float(validate=validate.Range(min=0))
    compare_at_price = fields.Float(allow_none=True, validate=validate.Range(min=0))
    category_id = fields.Str(allow_none=True)
    brand = fields.Str(allow_none=True)
    sku = fields.Str(allow_none=True, validate=validate.Length(max=100))
    images = fields.List(fields.Nested(ImageSchema))
    variants = fields.List(fields.Nested(VariantSchema))
    inventory = fields.Nested(InventorySchema)
    specifications = fields.Dict()
    seo = fields.Nested(SEOSchema)
    status = fields.Str(validate=validate.OneOf(['draft', 'active', 'archived']))
    featured = fields.Bool()


class ProductQuerySchema(Schema):
    """Schema for product query parameters"""
    
    class Meta:
        unknown = EXCLUDE
    
    page = fields.Int(missing=1, validate=validate.Range(min=1))
    limit = fields.Int(missing=20, validate=validate.Range(min=1, max=100))
    
    # Filters
    category_id = fields.Str()
    status = fields.Str(validate=validate.OneOf(['draft', 'active', 'archived']))
    featured = fields.Bool()
    brand = fields.Str()
    
    # Price range
    min_price = fields.Float(validate=validate.Range(min=0))
    max_price = fields.Float(validate=validate.Range(min=0))
    
    # Search
    search = fields.Str()
    
    # Sorting
    sort_by = fields.Str(
        missing='created_at',
        validate=validate.OneOf([
            'created_at', 'updated_at', 'price', 'name', 'ratings.average'
        ])
    )
    sort_order = fields.Str(
        missing='desc',
        validate=validate.OneOf(['asc', 'desc'])
    )
    
    @validates('max_price')
    def validate_price_range(self, value):
        # This will be called with the entire data dict in practice
        # But we handle it in the service layer for better control
        pass


# Schema instances
product_create_schema = ProductCreateSchema()
product_update_schema = ProductUpdateSchema()
product_query_schema = ProductQuerySchema()
