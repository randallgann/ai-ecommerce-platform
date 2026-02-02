"""REST API routes."""

from flask import Blueprint, jsonify, request
from app.services.inventory import get_products, get_product_by_id, get_low_stock_alerts
from app.services.recommendations import get_recommendations, get_cart_recommendations
from app.services.analytics import get_sales_trends, get_category_stats

api_bp = Blueprint('api', __name__)


@api_bp.route('/products')
def list_products():
    """List all products."""
    category = request.args.get('category')
    products = get_products(category=category)
    return jsonify({'products': products, 'count': len(products)})


@api_bp.route('/products/<int:product_id>')
def get_product(product_id):
    """Get a single product."""
    product = get_product_by_id(product_id)
    if not product:
        return jsonify({'error': 'Product not found'}), 404
    return jsonify(product)


@api_bp.route('/recommendations/<customer_id>')
def get_customer_recommendations(customer_id):
    """Get personalized recommendations for a customer."""
    limit = request.args.get('limit', 4, type=int)
    recommendations = get_recommendations(customer_id, limit=limit)
    return jsonify({
        'customer_id': customer_id,
        'recommendations': recommendations,
        'count': len(recommendations)
    })


@api_bp.route('/recommendations/similar/<int:product_id>')
def get_similar_products(product_id):
    """Get similar products."""
    limit = request.args.get('limit', 4, type=int)
    similar = get_recommendations(product_id=product_id, limit=limit)
    return jsonify({
        'product_id': product_id,
        'similar': similar,
        'count': len(similar)
    })


@api_bp.route('/recommendations/cart', methods=['POST'])
def get_cart_suggestions():
    """Get recommendations based on cart contents."""
    data = request.get_json() or {}
    cart_items = data.get('items', [])
    limit = data.get('limit', 3)
    suggestions = get_cart_recommendations(cart_items, limit=limit)
    return jsonify({
        'suggestions': suggestions,
        'count': len(suggestions)
    })


@api_bp.route('/analytics/trends')
def get_trends():
    """Get sales trends data."""
    days = request.args.get('days', 30, type=int)
    trends = get_sales_trends(days=days)
    return jsonify(trends)


@api_bp.route('/analytics/categories')
def get_categories():
    """Get category statistics."""
    stats = get_category_stats()
    return jsonify(stats)


@api_bp.route('/inventory/alerts')
def get_alerts():
    """Get low stock alerts."""
    alerts = get_low_stock_alerts()
    return jsonify({
        'alerts': alerts,
        'count': len(alerts)
    })
