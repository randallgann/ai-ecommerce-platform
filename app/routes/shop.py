"""Shop routes."""

from flask import Blueprint, render_template, session
from app.services.inventory import get_products, get_product_by_id
from app.services.recommendations import get_recommendations

shop_bp = Blueprint('shop', __name__)


@shop_bp.route('/')
def index():
    """Render the shop homepage."""
    products = get_products()
    featured = products[:4] if len(products) >= 4 else products

    # Get personalized recommendations
    customer_id = session.get('customer_id', 'guest')
    recommendations = get_recommendations(customer_id, limit=4)

    return render_template('shop/index.html',
                         featured=featured,
                         recommendations=recommendations)


@shop_bp.route('/products')
def products():
    """List all products."""
    all_products = get_products()
    return render_template('shop/products.html', products=all_products)


@shop_bp.route('/product/<int:product_id>')
def product_detail(product_id):
    """Show product details."""
    product = get_product_by_id(product_id)
    if not product:
        return render_template('shop/404.html'), 404

    # Get similar products
    similar = get_recommendations(product_id=product_id, limit=4)

    return render_template('shop/product.html',
                         product=product,
                         similar=similar)


@shop_bp.route('/health')
def health():
    """Health check endpoint for Cloud Run."""
    return {'status': 'healthy'}, 200
