"""Inventory management service."""

from typing import Optional

# In-memory product store (would be database in production)
_products = {}


def init_sample_data():
    """Initialize sample product data."""
    global _products

    sample_products = [
        {
            'id': 1,
            'name': 'Wireless Bluetooth Headphones',
            'description': 'Premium noise-canceling headphones with 30-hour battery life',
            'price': 149.99,
            'category': 'Electronics',
            'stock': 45,
            'image': 'headphones.jpg',
            'rating': 4.5,
            'reviews': 128
        },
        {
            'id': 2,
            'name': 'Smart Fitness Watch',
            'description': 'Track your health with heart rate monitoring and GPS',
            'price': 199.99,
            'category': 'Electronics',
            'stock': 32,
            'image': 'watch.jpg',
            'rating': 4.7,
            'reviews': 256
        },
        {
            'id': 3,
            'name': 'Organic Coffee Beans',
            'description': 'Premium single-origin Arabica beans, 1lb bag',
            'price': 24.99,
            'category': 'Food & Beverage',
            'stock': 120,
            'image': 'coffee.jpg',
            'rating': 4.8,
            'reviews': 512
        },
        {
            'id': 4,
            'name': 'Ergonomic Office Chair',
            'description': 'Adjustable lumbar support and breathable mesh back',
            'price': 349.99,
            'category': 'Furniture',
            'stock': 18,
            'image': 'chair.jpg',
            'rating': 4.4,
            'reviews': 89
        },
        {
            'id': 5,
            'name': 'Portable Power Bank',
            'description': '20000mAh fast charging battery pack',
            'price': 49.99,
            'category': 'Electronics',
            'stock': 78,
            'image': 'powerbank.jpg',
            'rating': 4.6,
            'reviews': 341
        },
        {
            'id': 6,
            'name': 'Yoga Mat Premium',
            'description': 'Extra thick eco-friendly exercise mat',
            'price': 39.99,
            'category': 'Sports & Fitness',
            'stock': 65,
            'image': 'yogamat.jpg',
            'rating': 4.5,
            'reviews': 178
        },
        {
            'id': 7,
            'name': 'Stainless Steel Water Bottle',
            'description': 'Vacuum insulated, keeps drinks cold 24hrs',
            'price': 29.99,
            'category': 'Sports & Fitness',
            'stock': 95,
            'image': 'bottle.jpg',
            'rating': 4.7,
            'reviews': 423
        },
        {
            'id': 8,
            'name': 'Wireless Charging Pad',
            'description': 'Fast 15W Qi-compatible charger',
            'price': 34.99,
            'category': 'Electronics',
            'stock': 8,
            'image': 'charger.jpg',
            'rating': 4.3,
            'reviews': 156
        },
        {
            'id': 9,
            'name': 'LED Desk Lamp',
            'description': 'Adjustable brightness with USB charging port',
            'price': 44.99,
            'category': 'Home & Office',
            'stock': 42,
            'image': 'lamp.jpg',
            'rating': 4.6,
            'reviews': 234
        },
        {
            'id': 10,
            'name': 'Mechanical Keyboard',
            'description': 'RGB backlit with Cherry MX switches',
            'price': 129.99,
            'category': 'Electronics',
            'stock': 25,
            'image': 'keyboard.jpg',
            'rating': 4.8,
            'reviews': 567
        },
        {
            'id': 11,
            'name': 'Plant-Based Protein Powder',
            'description': 'Organic pea protein, chocolate flavor, 2lb',
            'price': 39.99,
            'category': 'Food & Beverage',
            'stock': 55,
            'image': 'protein.jpg',
            'rating': 4.4,
            'reviews': 289
        },
        {
            'id': 12,
            'name': 'Bamboo Cutting Board Set',
            'description': '3-piece set with juice grooves',
            'price': 34.99,
            'category': 'Home & Kitchen',
            'stock': 38,
            'image': 'cuttingboard.jpg',
            'rating': 4.5,
            'reviews': 145
        },
    ]

    _products = {p['id']: p for p in sample_products}


def get_products(category: Optional[str] = None) -> list:
    """Get all products, optionally filtered by category."""
    products = list(_products.values())
    if category:
        products = [p for p in products if p['category'] == category]
    return products


def get_product_by_id(product_id: int) -> Optional[dict]:
    """Get a product by ID."""
    return _products.get(product_id)


def get_categories() -> list:
    """Get all unique categories."""
    return list(set(p['category'] for p in _products.values()))


def get_low_stock_alerts(threshold: int = 10) -> list:
    """Get products with low stock."""
    return [
        {
            'product': p,
            'severity': 'critical' if p['stock'] < 5 else 'warning'
        }
        for p in _products.values()
        if p['stock'] < threshold
    ]


def update_stock(product_id: int, quantity: int) -> bool:
    """Update product stock."""
    if product_id in _products:
        _products[product_id]['stock'] = max(0, quantity)
        return True
    return False
