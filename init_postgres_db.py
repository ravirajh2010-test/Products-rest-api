#!/usr/bin/env python
"""Create PostgreSQL database and tables"""
import subprocess
import time
from sqlalchemy import text, create_engine
from app.database import Base, engine
from app.models.product import Product
from app.models.order import Order, OrderItem
from app.models.user import User

def create_postgres_db():
    """Create the PostgreSQL database if it doesn't exist"""
    # Connection to default postgres database
    default_engine = create_engine(
        "postgresql://postgres:ravi@localhost:5432/postgres",
        isolation_level="AUTOCOMMIT"
    )
    
    try:
        with default_engine.connect() as conn:
            # Check if database exists
            result = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = 'products_db'")
            )
            if not result.fetchone():
                print("Creating database 'products_db'...")
                conn.execute(text("CREATE DATABASE products_db"))
                print("✅ Database 'products_db' created")
            else:
                print("✅ Database 'products_db' already exists")
    except Exception as e:
        print(f"❌ Error creating database: {e}")
        return False
    finally:
        default_engine.dispose()
    
    return True

def create_tables():
    """Create all tables in the database"""
    try:
        print("\nCreating tables...")
        Base.metadata.create_all(bind=engine)
        print("✅ Database tables created successfully!")
        return True
    except Exception as e:
        print(f"❌ Error creating tables: {e}")
        return False

if __name__ == "__main__":
    print("🔧 PostgreSQL Database Setup\n")
    
    if create_postgres_db():
        if create_tables():
            print("\n✅ Database setup completed!")
        else:
            print("\n❌ Failed to create tables")
    else:
        print("\n❌ Failed to create database")
