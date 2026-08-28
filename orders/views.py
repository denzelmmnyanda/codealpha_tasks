from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from .models import Order, OrderItem
from .forms import OrderCreateForm
from cart.cart import Cart


@login_required
def order_create(request):
    cart = Cart(request)

    if len(cart) == 0:
        messages.info(request, 'Your cart is empty — add something before checking out.')
        return redirect('shop:product_list')

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            # Re-check stock at checkout time in case it changed since items were added
            for item in cart:
                if item['quantity'] > item['product'].stock:
                    messages.error(
                        request,
                        f'Sorry, only {item["product"].stock} of "{item["product"].name}" left — please update your cart.'
                    )
                    return redirect('cart:cart_detail')

            with transaction.atomic():
                order = form.save(commit=False)
                order.user = request.user
                order.save()
                for item in cart:
                    product = item['product']
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        price=item['price'],
                        quantity=item['quantity']
                    )
                    product.stock -= item['quantity']
                    product.save(update_fields=['stock'])
                cart.clear()
            messages.success(request, 'Your order has been placed!')
            return render(request, 'orders/created.html', {'order': order})
    else:
        initial = {'email': request.user.email} if request.user.email else {}
        form = OrderCreateForm(initial=initial)

    return render(request, 'orders/create.html', {'cart': cart, 'form': form})


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items__product')
    return render(request, 'orders/history.html', {'orders': orders})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/detail.html', {'order': order})
