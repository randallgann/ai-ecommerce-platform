"""Shopping cart routes."""

from flask import Blueprint, render_template, session, redirect, url_for, request, jsonify
from app.services.inventory import get_product_by_id
from app.services.recommendations import get_cart_recommendations

cart_bp = Blueprint('cart', __name__)


def get_cart():
    """Get the current cart from session."""
    return session.get('cart', {})


def save_cart(cart):
    """Save cart to session."""
    session['cart'] = cart


@cart_bp.route('/')
def view_cart():
    """View the shopping cart."""
    cart = get_cart()
    items = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_product_by_id(int(product_id))
        if product:
            item_total = product['price'] * quantity
            items.append({
                'product': product,
                'quantity': quantity,
                'total': item_total
            })
            total += item_total

    # Get AI suggestions for cart
    suggestions = get_cart_recommendations(list(cart.keys()), limit=3)

    return render_template('shop/cart.html',
                         items=items,
                         total=total,
                         suggestions=suggestions)


@cart_bp.route('/add/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    """Add a product to the cart."""
    cart = get_cart()
    quantity = int(request.form.get('quantity', 1))

    product_id_str = str(product_id)
    if product_id_str in cart:
        cart[product_id_str] += quantity
    else:
        cart[product_id_str] = quantity

    save_cart(cart)

    if request.headers.get('Accept') == 'application/json':
        return jsonify({'success': True, 'cart_count': sum(cart.values())})

    return redirect(url_for('cart.view_cart'))


@cart_bp.route('/remove/<int:product_id>', methods=['POST'])
def remove_from_cart(product_id):
    """Remove a product from the cart."""
    cart = get_cart()
    product_id_str = str(product_id)

    if product_id_str in cart:
        del cart[product_id_str]
        save_cart(cart)

    return redirect(url_for('cart.view_cart'))


@cart_bp.route('/update/<int:product_id>', methods=['POST'])
def update_quantity(product_id):
    """Update product quantity in cart."""
    cart = get_cart()
    quantity = int(request.form.get('quantity', 1))
    product_id_str = str(product_id)

    if quantity > 0:
        cart[product_id_str] = quantity
    elif product_id_str in cart:
        del cart[product_id_str]

    save_cart(cart)
    return redirect(url_for('cart.view_cart'))


@cart_bp.route('/checkout')
def checkout():
    """Checkout page."""
    cart = get_cart()
    if not cart:
        return redirect(url_for('cart.view_cart'))

    items = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_product_by_id(int(product_id))
        if product:
            item_total = product['price'] * quantity
            items.append({
                'product': product,
                'quantity': quantity,
                'total': item_total
            })
            total += item_total

    return render_template('shop/checkout.html', items=items, total=total)
