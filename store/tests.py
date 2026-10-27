from django.test import TestCase
from django.contrib.auth.models import User
from .models import Product, PhysicalProduct, DigitalProduct, CustomerOrder, OrderItem
from decimal import Decimal


class PyCommerceTests(TestCase):

    def setUp(self):
        # This runs before every single test to set up our data
        self.user = User.objects.create_user(username='testuser', password='Password123!')

        # Base Product (Should default to base price)
        self.base_product = Product.objects.create(
            name="Base Item", description="Test", price=Decimal('100.00')
        )

        # Physical Product (Price + Shipping)
        self.physical_product = PhysicalProduct.objects.create(
            name="Laptop", description="Test", price=Decimal('1000.00'), shipping_cost=Decimal('50.00')
        )

        # Digital Product (10% discount)
        self.digital_product = DigitalProduct.objects.create(
            name="E-Book", description="Test", price=Decimal('100.00'), download_link="http://test.com", file_size_mb=5
        )

    def test_polymorphism(self):
        """Test that OOP polymorphism calculates the correct final price."""
        # Base product should be 100
        self.assertEqual(self.base_product.get_final_price(), Decimal('100.00'))
        # Physical product should be 1000 + 50 = 1050
        self.assertEqual(self.physical_product.get_final_price(), Decimal('1050.00'))
        # Digital product should be 100 - 10% = 90
        self.assertEqual(self.digital_product.get_final_price(), Decimal('90.00'))

    def test_parent_child_relationship(self):
        """Test that a CustomerOrder groups multiple OrderItems correctly."""
        order = CustomerOrder.objects.create(customer=self.user)

        # Add 2 laptops and 1 E-Book
        OrderItem.objects.create(order=order, product=self.physical_product, quantity=2)
        OrderItem.objects.create(order=order, product=self.digital_product, quantity=1)

        # 2 laptops = 2100, 1 E-Book = 90. Total = 2190
        self.assertEqual(order.get_grand_total(), Decimal('2190.00'))
        # Ensure there are exactly 2 items attached to the order
        self.assertEqual(order.orderitem_set.count(), 2)

    def test_user_receipt_numbering(self):
        """Test that orders are numbered sequentially per user."""
        order1 = CustomerOrder.objects.create(customer=self.user)
        order2 = CustomerOrder.objects.create(customer=self.user)

        self.assertEqual(order1.get_user_receipt_number(), 1)
        self.assertEqual(order2.get_user_receipt_number(), 2)