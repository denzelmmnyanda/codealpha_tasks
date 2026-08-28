from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from shop.models import Product
from shop.forms import CartAddProductForm
from .cart import Cart


@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = CartAddProductForm(request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        existing_qty = cart.cart.get(str(product.id), {}).get('quantity', 0)
        new_qty = cd['quantity'] if cd['override'] else existing_qty + cd['quantity']

        if product.stock == 0:
            messages.error(request, f'"{product.name}" is out of stock.')
        elif new_qty > product.stock:
            messages.warning(
                request,
                f'Only {product.stock} of "{product.name}" available — added the max we have in stock.'
            )
            cart.add(product=product, quantity=product.stock, override_quantity=True)
        else:
            cart.add(product=product, quantity=cd['quantity'], override_quantity=cd['override'])
            messages.success(request, f'"{product.name}" added to your cart.')
    return redirect('cart:cart_detail')


@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.info(request, f'"{product.name}" removed from your cart.')
    return redirect('cart:cart_detail')


def cart_detail(request):
    cart = Cart(request)
    for item in cart:
        item['update_quantity_form'] = CartAddProductForm(initial={
            'quantity': item['quantity'],
            'override': True
        })
    return render(request, 'cart/detail.html', {'cart': cart})
