from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from .models import Product, CartItem, Order, OrderItem

def product_list(request):
    products = Product.objects.all().order_by("-created_at")
    return render(request, "store/products.html", {"products": products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "store/detail.html", {"product": product})

@login_required
def add_to_cart(request, pk):
    if request.method == "POST":
        product = get_object_or_404(Product, pk=pk)
        item, created = CartItem.objects.get_or_create(user=request.user, product=product)
        if not created: item.quantity += 1
        item.save()
        messages.success(request, f"{product.name} added to your cart.")
    return redirect("store:cart")

@login_required
def cart(request):
    items = CartItem.objects.filter(user=request.user).select_related("product")
    total = sum((i.subtotal for i in items), start=0)
    return render(request, "store/cart.html", {"items": items, "total": total})

@login_required
def update_cart(request, pk):
    if request.method == "POST":
        item = get_object_or_404(CartItem, pk=pk, user=request.user)
        try: qty = int(request.POST.get("quantity", "1"))
        except ValueError: qty = 1
        if qty <= 0: item.delete()
        else:
            item.quantity = min(qty, 99)
            item.save()
    return redirect("store:cart")

@login_required
def checkout(request):
    if request.method != "POST": return redirect("store:cart")
    with transaction.atomic():
        items = list(CartItem.objects.filter(user=request.user).select_related("product"))
        if not items:
            messages.error(request, "Your cart is empty.")
            return redirect("store:cart")
        for item in items:
            if item.quantity > item.product.stock:
                messages.error(request, f"Not enough stock for {item.product.name}.")
                return redirect("store:cart")
        total = sum((i.subtotal for i in items), start=0)
        order = Order.objects.create(user=request.user, total=total)
        for item in items:
            OrderItem.objects.create(order=order, product_name=item.product.name,
                                     unit_price=item.product.price, quantity=item.quantity)
            item.product.stock -= item.quantity
            item.product.save(update_fields=["stock"])
        CartItem.objects.filter(user=request.user).delete()
    messages.success(request, "Order placed successfully.")
    return redirect("store:orders")

@login_required
def orders(request):
    data = Order.objects.filter(user=request.user).prefetch_related("items").order_by("-created_at")
    return render(request, "store/orders.html", {"orders": data})
