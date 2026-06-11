from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from cart.models import Cart
from .models import Order, SellerNotification

@login_required
def checkout(request):
    cart_items = Cart.objects.filter(
        user=request.user
    ).select_related('product')

    if not cart_items.exists():
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart')

    for item in cart_items:
        Order.objects.create(
            user=request.user,
            product=item.product,
            quantity=item.quantity,
            total_price=item.product.price * item.quantity,
        )
    cart_items.delete()

    messages.success(request, 'Order placed successfully!')
    return redirect('orders')

@login_required
def order_list(request):
    notification = None
    if request.user.role == 'buyer':
        orders = Order.objects.filter(user=request.user).select_related('product')
    else:
        orders = Order.objects.filter(product__seller=request.user).select_related('product', 'user')
        notification = SellerNotification.objects.filter(seller=request.user).first()
    return render(request, 'orders/order_list.html', {
        'orders': orders,
        'notification': notification,
    })


@login_required
def accept_order(request, order_id):
    if request.user.role != 'seller':
        messages.error(request, 'Only sellers can accept orders.')
        return redirect('orders')

    order = get_object_or_404(
        Order,
        id=order_id,
        product__seller=request.user,
    )

    if order.status != 'pending':
        messages.warning(request, 'This order has already been processed.')
        return redirect('orders')

    order.status = 'accepted'
    order.save()
    messages.success(request, f'Order for {order.product.name} accepted.')
    return redirect('orders')