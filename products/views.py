from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ProductForm
from .models import Product
from cart.models import Cart


def product_list(request):
    if request.user.is_authenticated and request.user.role == 'seller':
        products = Product.objects.filter(seller=request.user)
    else:
        products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})


@login_required
def add_product(request):
    if request.user.role != 'seller':
        messages.error(request, 'Only sellers can add products.')
        return redirect('product-list')
    form = ProductForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        product = form.save(commit=False)
        product.seller = request.user
        product.save()
        messages.success(request, 'Product added successfully.')
        return redirect('product-list')
    return render(request, 'products/add_products.html', {'form': form})


@login_required
def edit_product(request, product_id):
    if request.user.role != 'seller':
        messages.error(request, 'Only sellers can edit products.')
        return redirect('product-list')
    product = get_object_or_404(Product, id=product_id, seller=request.user)
    form = ProductForm(request.POST or None, instance=product)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Product updated successfully.')
        return redirect('product-list')
    return render(request, 'products/edit_product.html', {'form': form, 'product': product})


@login_required
def delete_product(request, product_id):
    if request.user.role != 'seller':
        messages.error(request, 'Only sellers can delete products.')
        return redirect('product-list')
    if request.method != 'POST':
        return redirect('product-list')
    product = get_object_or_404(Product, id=product_id, seller=request.user)
    product_name = product.name
    product.delete()
    messages.success(request, f'"{product_name}" deleted successfully.')
    return redirect('product-list')


@login_required
def buy_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        Cart.objects.create(user=request.user, product=product)
        return render(request, 'products/success.html')
    return render(request, 'products/buy_product.html', {'product': product})
