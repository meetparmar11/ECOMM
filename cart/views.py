from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Cart
from products.models import Product


@login_required
def cart_view(request):
    cart_items = Cart.objects.filter(user=request.user)
    return render(request, 'cart/cart.html', {'cart_items': cart_items})


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if product.quantity > 0:
        Cart.objects.create(user=request.user, product=product)
        product.quantity -= 1
        product.save()
        messages.success(request, 'Product added to cart successfully.')
    else:
        messages.error(request, 'Out Of Stock')
    return redirect('cart')


