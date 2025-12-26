from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from .models import Product, CartItem

@login_required
def shop_view(request):
    products = Product.objects.all()
    can_manage = request.user.has_perm('shop.add_product')
    return render(request, 'shop/shop.html', {
        'products': products,
        'can_manage': can_manage,
    })

@login_required
def product_create(request):
    if not request.user.has_perm('shop.add_product'):
        return render(request, '403.html')
    
    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description', '')
        price = request.POST.get('price')
        if name and price:
            Product.objects.create(
                name=name,
                description=description,
                price=price
            )
        return redirect('shop:shop')
    
    return render(request, 'shop/product_form.html')

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    CartItem.objects.get_or_create(user=request.user, product=product)
    messages.success(request, "Товар добавлен в корзину")
    return redirect('shop:shop')


@login_required
def cart_view(request):
    cart_items = CartItem.objects.filter(user=request.user).select_related('product')
    products = [item.product for item in cart_items]
    return render(request, 'shop/cart.html', {'products': products})