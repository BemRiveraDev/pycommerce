from django.contrib import admin
from .models import Product, PhysicalProduct, DigitalProduct, CustomerOrder, OrderItem

admin.site.register(Product)
admin.site.register(PhysicalProduct)
admin.site.register(DigitalProduct)


# This lets us see the items directly inside the Order Receipt in the admin panel
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1  # Keeps one empty slot to add new items
    readonly_fields = ('get_total',)


# Customize how the CustomerOrder looks in the admin panel
@admin.register(CustomerOrder)
class CustomerOrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInline]
    list_display = ('id', 'customer', 'order_date', 'get_grand_total')
    list_filter = ('order_date', 'customer')

    # Display the total price in the admin list
    def get_grand_total(self, obj):
        return f"${obj.get_grand_total():.2f}"

    get_grand_total.short_description = 'Grand Total'