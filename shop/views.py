
from django.shortcuts import render, get_object_or_404, redirect
from .models import Item
from .forms import ItemForm

# --- Admin CRUD views (already present) ---
def item_list(request):
    items = Item.objects.all().order_by('name')
    return render(request, 'shop/item_list.html', {'items': items})

def item_create(request):
    if request.method == 'POST':
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('item-list')
    else:
        form = ItemForm()
    return render(request, 'shop/item_form.html', {'form': form, 'title': 'Add Item'})

def item_edit(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('item-list')
    else:
        form = ItemForm(instance=item)
    return render(request, 'shop/item_form.html', {'form': form, 'title':'Edit Item'})

def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item-list')
    return render(request, 'shop/item_confirm_delete.html', {'item': item})

# --- Customer-facing views ---
from django.views.decorators.cache import never_cache

@never_cache
def menu(request):
    items = Item.objects.filter(available=True).order_by('name')
    return render(request, 'shop/menu.html', {'items': items})

from django.http import JsonResponse

def add_to_cart(request, pk):
    item = get_object_or_404(Item, pk=pk)
    cart = request.session.get('cart', {})

    if str(pk) in cart:
        cart[str(pk)]['quantity'] += 1
    else:
        cart[str(pk)] = {
            'name': item.name,
            'price': float(item.price),
            'quantity': 1,
            'total': float(item.price),
        }

    cart[str(pk)]['total'] = cart[str(pk)]['price'] * cart[str(pk)]['quantity']
    request.session['cart'] = cart
    request.session.modified = True
    messages.success(request, f"{item.name} added to cart!")

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'success': True})

    return redirect('menu')


def cart(request):
    cart = request.session.get('cart', {})
    for item in cart.values():
        item['total'] = float(item['price']) * item['quantity']  # ✅ ensure float
    grand_total = sum(item['total'] for item in cart.values())
    return render(request, 'shop/cart.html', {'cart_items': cart, 'grand_total': grand_total})
from django.contrib import messages
from django.shortcuts import redirect
from django.shortcuts import render, redirect

def checkout(request):
    if 'cart' in request.session:
        del request.session['cart']  # Clear the cart
    return render(request, 'shop/checkout.html')  # Render a separate success page


# views.py

def order_success(request):
    """
    Display simple 'Order Placed Successfully' message
    """
    return render(request, 'shop/checkout.html')  # Your template with success message





