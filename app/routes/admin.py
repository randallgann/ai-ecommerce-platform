"""Admin dashboard routes."""

from flask import Blueprint, render_template
from app.services.inventory import get_products, get_low_stock_alerts
from app.services.analytics import get_sales_trends, get_category_stats, get_dashboard_stats

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/')
def dashboard():
    """Admin dashboard."""
    stats = get_dashboard_stats()
    alerts = get_low_stock_alerts()
    trends = get_sales_trends(days=7)

    return render_template('admin/dashboard.html',
                         stats=stats,
                         alerts=alerts,
                         trends=trends)


@admin_bp.route('/products')
def products():
    """Product management."""
    all_products = get_products()
    return render_template('admin/products.html', products=all_products)


@admin_bp.route('/analytics')
def analytics():
    """Analytics page."""
    trends = get_sales_trends(days=30)
    categories = get_category_stats()

    return render_template('admin/analytics.html',
                         trends=trends,
                         categories=categories)
