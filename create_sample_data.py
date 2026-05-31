import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from store.models import Category, Product
from django.contrib.auth.models import User

# Create categories
categories = [
    'Electronics', 'Clothing', 'Books', 'Home & Garden', 'Sports', 'Toys'
]

for cat_name in categories:
    Category.objects.get_or_create(
        name=cat_name,
        slug=cat_name.lower().replace(' & ', '-').replace(' ', '-')
    )

# Create sample products
electronics = Category.objects.get(name='Electronics')
products_data = [
    ('Smartphone X', 'Latest smartphone with amazing features', 699.99, 50, electronics),
    ('Laptop Pro', 'High performance laptop for professionals', 1299.99, 30, electronics),
    ('Wireless Headphones', 'Noise cancelling bluetooth headphones', 199.99, 100, electronics),
]

for name, desc, price, stock, cat in products_data:
    Product.objects.get_or_create(
        name=name,
        defaults={
            'slug': name.lower().replace(' ', '-'),
            'description': desc,
            'price': price,
            'stock': stock,
            'category': cat,
            'is_active': True,
            'is_featured': True,
        }
    )

print("Sample data created successfully!")