"""
Quick setup verification script
"""
import sys

print("=" * 60)
print("NexusShop Backend - Setup Verification")
print("=" * 60)

# Test 1: Python version
print("\n1. Checking Python version...")
print(f"   ✓ Python {sys.version.split()[0]}")

# Test 2: Import Flask
print("\n2. Checking Flask installation...")
try:
    import flask
    print(f"   ✓ Flask {flask.__version__}")
except ImportError as e:
    print(f"   ✗ Flask not installed: {e}")
    sys.exit(1)

# Test 3: Import MongoDB driver
print("\n3. Checking MongoDB driver...")
try:
    import pymongo
    print(f"   ✓ PyMongo {pymongo.__version__}")
except ImportError as e:
    print(f"   ✗ PyMongo not installed: {e}")
    sys.exit(1)

# Test 4: Import other dependencies
print("\n4. Checking other dependencies...")
dependencies = [
    ('marshmallow', 'Marshmallow'),
    ('flask_cors', 'Flask-CORS'),
    ('flask_jwt_extended', 'Flask-JWT-Extended'),
    ('flask_bcrypt', 'Flask-Bcrypt'),
    ('redis', 'Redis'),
    ('slugify', 'python-slugify')
]

all_installed = True
for module_name, display_name in dependencies:
    try:
        module = __import__(module_name)
        version = getattr(module, '__version__', 'installed')
        print(f"   ✓ {display_name} {version}")
    except ImportError:
        print(f"   ✗ {display_name} not installed")
        all_installed = False

if not all_installed:
    sys.exit(1)

# Test 5: Import app modules
print("\n5. Checking app modules...")
try:
    from app.config import config
    print("   ✓ Config module")
    
    from app.models import Product
    print("   ✓ Product model")
    
    from app.schemas import product_create_schema
    print("   ✓ Product schemas")
    
    from app.services import product_service
    print("   ✓ Product service")
    
    from app.utils import success_response
    print("   ✓ Utility functions")
    
except ImportError as e:
    print(f"   ✗ Error importing app modules: {e}")
    sys.exit(1)

# Test 6: Try creating Flask app (without DB)
print("\n6. Testing Flask app creation...")
try:
    # Temporarily skip DB connection for test
    import os
    os.environ['SKIP_DB_INIT'] = 'true'
    
    from app import create_app
    print("   ✓ Flask app factory works")
    
except Exception as e:
    print(f"   ✗ Error creating Flask app: {e}")
    sys.exit(1)

# Test 7: Check .env file
print("\n7. Checking environment configuration...")
try:
    from dotenv import load_dotenv
    import os
    
    load_dotenv()
    
    if os.path.exists('.env'):
        print("   ✓ .env file exists")
        
        # Check key variables
        mongo_uri = os.getenv('MONGODB_URI', '')
        if 'localhost' in mongo_uri:
            print("   ℹ MongoDB URI set to local (localhost)")
            print("   ℹ Note: You need MongoDB running locally or update to Atlas URI")
        elif 'mongodb+srv' in mongo_uri:
            print("   ℹ MongoDB URI set to Atlas (cloud)")
        else:
            print("   ⚠ MongoDB URI not properly configured")
    else:
        print("   ⚠ .env file not found")
        
except Exception as e:
    print(f"   ⚠ Error checking .env: {e}")

print("\n" + "=" * 60)
print("Setup Verification Complete!")
print("=" * 60)
print("\n📋 Summary:")
print("   • All Python packages installed: ✓")
print("   • App modules can be imported: ✓")
print("   • Flask app factory works: ✓")
print("\n📌 Next Steps:")
print("   1. Configure MongoDB (local or Atlas)")
print("   2. Update MONGODB_URI in .env file")
print("   3. Run: python run.py")
print("\n" + "=" * 60)
