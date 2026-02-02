"""Analytics service for sales and customer insights."""

import random
from datetime import datetime, timedelta
from app.services.inventory import get_products, get_categories


def get_sales_trends(days: int = 30) -> dict:
    """Get sales trend data.

    In production, this would query actual sales data.
    For demo, generates realistic sample data.
    """
    labels = []
    sales = []
    orders = []

    base_sales = 2500
    base_orders = 45

    for i in range(days):
        date = datetime.now() - timedelta(days=days - i - 1)
        labels.append(date.strftime('%m/%d'))

        # Add some realistic variation
        day_of_week = date.weekday()
        weekend_boost = 1.3 if day_of_week >= 5 else 1.0

        daily_sales = base_sales * weekend_boost * (0.8 + random.random() * 0.4)
        daily_orders = int(base_orders * weekend_boost * (0.8 + random.random() * 0.4))

        sales.append(round(daily_sales, 2))
        orders.append(daily_orders)

    return {
        'labels': labels,
        'sales': sales,
        'orders': orders,
        'total_sales': sum(sales),
        'total_orders': sum(orders),
        'avg_order_value': round(sum(sales) / sum(orders), 2) if sum(orders) > 0 else 0
    }


def get_category_stats() -> dict:
    """Get sales statistics by category."""
    categories = get_categories()
    products = get_products()

    stats = []
    for category in categories:
        cat_products = [p for p in products if p['category'] == category]

        # Generate demo stats
        total_stock = sum(p['stock'] for p in cat_products)
        avg_rating = sum(p['rating'] for p in cat_products) / len(cat_products) if cat_products else 0

        stats.append({
            'category': category,
            'product_count': len(cat_products),
            'total_stock': total_stock,
            'avg_rating': round(avg_rating, 2),
            'revenue': round(random.uniform(5000, 25000), 2)  # Demo data
        })

    return {
        'categories': stats,
        'total_categories': len(categories)
    }


def get_dashboard_stats() -> dict:
    """Get summary statistics for admin dashboard."""
    products = get_products()
    trends = get_sales_trends(days=7)

    return {
        'total_products': len(products),
        'total_stock': sum(p['stock'] for p in products),
        'low_stock_count': len([p for p in products if p['stock'] < 10]),
        'weekly_sales': trends['total_sales'],
        'weekly_orders': trends['total_orders'],
        'avg_order_value': trends['avg_order_value'],
        'top_category': max(get_category_stats()['categories'],
                          key=lambda x: x['revenue'])['category']
    }
