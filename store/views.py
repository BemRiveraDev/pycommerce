from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth.decorators import user_passes_test
from .models import Product, CustomerOrder, OrderItem
from .forms import CustomUserCreationForm
from decimal import Decimal


def home(request):
    # If the user is not logged in, show the Welcome landing page
    if not request.user.is_authenticated:
        return render(request, 'store/welcome.html')

    query = request.GET.get('q')
    filter_type = request.GET.get('filter', 'all') # Default to 'all'

    # Start with all products
    products = Product.objects.all()

    # Apply search filter if there's a query
    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )

    # Apply physical/digital filter
    if filter_type == 'physical':
        products = products.filter(physicalproduct__isnull=False)
    elif filter_type == 'digital':
        products = products.filter(digitalproduct__isnull=False)

    # Calculate the polymorphic price for each product
    for product in products:
        if hasattr(product, 'physicalproduct'):
            product.calculated_price = product.physicalproduct.get_final_price()
        elif hasattr(product, 'digitalproduct'):
            product.calculated_price = product.digitalproduct.get_final_price()
        else:
            product.calculated_price = product.get_final_price()

    return render(request, 'store/home.html', {
        'products': products,
        'query': query,
        'filter_type': filter_type
    })


# Only allow staff/superusers to view the sales report
@user_passes_test(lambda u: u.is_staff)
def sales_report(request):
    # Fetch the parent CustomerOrders, newest first
    orders = CustomerOrder.objects.all().order_by('-order_date')
    return render(request, 'store/report.html', {'orders': orders})


@user_passes_test(lambda u: not u.is_staff)
def user_receipts(request):
    # Only fetch parent CustomerOrders that belong to the logged-in user
    orders = CustomerOrder.objects.filter(customer=request.user).order_by('-order_date')
    return render(request, 'store/report.html', {'orders': orders})


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  # Send them to login after registering
    else:
        form = CustomUserCreationForm()

    return render(request, 'store/register.html', {'form': form})


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    # Get the cart from the session, or create an empty one
    cart = request.session.get('cart', {})

    # Add 1 to the quantity if it exists, otherwise set to 1
    product_id_str = str(product_id)
    if product_id_str in cart:
        cart[product_id_str] += 1
    else:
        cart[product_id_str] = 1

    request.session['cart'] = cart
    return redirect('home')


def view_cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = Decimal('0.00')

    # Loop through the cart and fetch the product details
    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)

        # We must use the polymorphic check again here!
        if hasattr(product, 'physicalproduct'):
            actual_product = product.physicalproduct
        elif hasattr(product, 'digitalproduct'):
            actual_product = product.digitalproduct
        else:
            actual_product = product

        final_price = actual_product.get_final_price()
        subtotal = final_price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'store/cart.html', {'cart_items': cart_items, 'total': total})


def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('home')

    if request.user.is_authenticated:
        # 1. Create the Parent Order (Receipt)
        new_order = CustomerOrder.objects.create(customer=request.user)

        # 2. Loop through cart and create the Child Items
        for product_id, quantity in cart.items():
            product = Product.objects.get(id=product_id)
            OrderItem.objects.create(
                order=new_order,
                product=product,
                quantity=quantity
            )

        # Clear the cart after checkout
        request.session['cart'] = {}

        # Redirect to their receipts (or sales report if admin)
        if request.user.is_staff:
            return redirect('sales_report')
        else:
            return redirect('user_receipts')

    else:
        return redirect('login')