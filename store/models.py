from django.db import models
from django.contrib.auth.models import User
from decimal import Decimal


# --- 1. INHERITANCE ---
# Base class for all products
class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    # Base method to be overridden (POLYMORPHISM)
    def get_final_price(self):
        return self.price


# Subclass 1 (Inherits from Product)
class PhysicalProduct(Product):
    weight_lbs = models.DecimalField(max_digits=5, decimal_places=2, default=1.0)
    shipping_cost = models.DecimalField(max_digits=5, decimal_places=2, default=5.00)

    # Overriding the base method (POLYMORPHISM)
    def get_final_price(self):
        return (self.price + self.shipping_cost).quantize(Decimal('0.01'))


# Subclass 2 (Inherits from Product)
class DigitalProduct(Product):
    download_link = models.URLField()
    file_size_mb = models.DecimalField(max_digits=5, decimal_places=2)

    # Overriding the base method (POLYMORPHISM)
    def get_final_price(self):
        # Digital products get a 10% discount!
        return (self.price * Decimal('0.90')).quantize(Decimal('0.01'))


# --- 2. PARENT-CHILD RELATIONSHIP (GROUPING ORDERS) ---

# Parent: The overall Receipt/Order
class CustomerOrder(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)

    def get_grand_total(self):
        # Loop through all attached items and sum their totals
        return sum(item.get_total() for item in self.orderitem_set.all())

    def get_user_receipt_number(self):
        # Count how many orders this specific customer made up to and including this one
        return CustomerOrder.objects.filter(
            customer=self.customer,
            id__lte=self.id
        ).count()

    def __str__(self):
        return f"Order #{self.get_user_receipt_number()} by {self.customer.username}"


# Child: The individual items inside the Receipt
class OrderItem(models.Model):
    order = models.ForeignKey(CustomerOrder, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def get_total(self):
        # Force Django to check the subclass and use its overridden method
        if hasattr(self.product, 'physicalproduct'):
            actual_product = self.product.physicalproduct
        elif hasattr(self.product, 'digitalproduct'):
            actual_product = self.product.digitalproduct
        else:
            actual_product = self.product

        return (actual_product.get_final_price() * self.quantity).quantize(Decimal('0.01'))

    def __str__(self):
        return f"{self.quantity}x {self.product.name} (Order #{self.order.id})"