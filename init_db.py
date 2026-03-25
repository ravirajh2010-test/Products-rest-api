#!/usr/bin/env python
"""Initialize database tables"""
from app.database import Base, engine
from app.models.product import Product

# Create all tables
Base.metadata.create_all(bind=engine)
print("✅ Database tables created successfully!")
