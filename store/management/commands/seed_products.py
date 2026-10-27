import random
from django.core.management.base import BaseCommand
from store.models import PhysicalProduct, DigitalProduct


class Command(BaseCommand):
    help = 'Seeds the database with fake physical and digital products'

    def handle(self, *args, **kwargs):
        self.stdout.write("Seeding products...")

        # Lists of words to generate fake product names
        adjectives = ["Wireless", "Mechanical", "Pro", "Ultra", "Gaming", "Ergonomic", "Smart", "Portable", "HD", "4K"]
        physical_items = ["Keyboard", "Mouse", "Monitor", "Headset", "Webcam", "Microphone", "Laptop Stand"]
        digital_items = ["E-Book", "Masterclass", "Cheat Sheet", "Wallpaper Pack", "Course", "Template"]

        # Create 25 Physical Products
        for _ in range(25):
            name = f"{random.choice(adjectives)} {random.choice(physical_items)}"
            price = round(random.uniform(15.00, 300.00), 2)
            shipping = round(random.uniform(5.00, 20.00), 2)

            PhysicalProduct.objects.create(
                name=name,
                description=f"A high-quality {name.lower()} perfect for your daily setup.",
                price=price,
                weight_lbs=round(random.uniform(0.5, 5.0), 2),
                shipping_cost=shipping
            )

        # Create 25 Digital Products
        for _ in range(25):
            name = f"{random.choice(adjectives)} {random.choice(digital_items)}"
            price = round(random.uniform(5.00, 99.00), 2)

            DigitalProduct.objects.create(
                name=name,
                description=f"Instantly download this {name.lower()} and level up your skills.",
                price=price,
                download_link="https://example.com/download",
                file_size_mb=round(random.uniform(1.0, 500.0), 2)
            )

        self.stdout.write(self.style.SUCCESS("Successfully added 50 products!"))