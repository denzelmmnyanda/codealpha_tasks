from pathlib import Path

from django.core.files import File
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from shop.models import Category, Product

CATEGORIES = ['Electronics', 'Home & Kitchen', 'Books', 'Fashion']

PRODUCTS = [
    ('Electronics', 'Wireless Headphones', 79.99, 25, 'Over-ear headphones with active noise cancellation.'),
    ('Electronics', 'Smart Watch', 149.00, 12, 'Fitness tracking, notifications, and a week of battery life.'),
    ('Electronics', 'Bluetooth Speaker', 45.50, 3, 'Compact speaker with rich bass and 12-hour playback.'),
    ('Home & Kitchen', 'Ceramic Pour-Over Set', 32.00, 18, 'A minimalist pour-over coffee dripper and matching mug.'),
    ('Home & Kitchen', 'Cast Iron Skillet', 54.00, 20, '10-inch pre-seasoned skillet, oven safe to 500°F.'),
    ('Home & Kitchen', 'Linen Throw Blanket', 39.99, 0, 'Soft, breathable linen blanket in natural tones.'),
    ('Books', 'Deep Work', 18.00, 30, 'Rules for focused success in a distracted world.'),
    ('Books', 'Atomic Habits', 16.50, 40, 'Tiny changes, remarkable results.'),
    ('Fashion', 'Canvas Tote Bag', 22.00, 50, 'Durable everyday tote made from heavyweight canvas.'),
    ('Fashion', 'Wool Beanie', 15.00, 4, 'Warm, ribbed-knit beanie for cold weather.'),
]


class Command(BaseCommand):
    help = 'Seeds the database with sample categories and products for demo purposes.'

    def handle(self, *args, **options):
        cat_objs = {}
        for name in CATEGORIES:
            cat, created = Category.objects.get_or_create(
                name=name, defaults={'slug': slugify(name)}
            )
            cat_objs[name] = cat
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {name}'))

        media_dir = Path(__file__).resolve().parents[3] / 'media' / 'products'

        for cat_name, name, price, stock, description in PRODUCTS:
            slug = slugify(name)
            product, created = Product.objects.get_or_create(
                name=name,
                defaults={
                    'slug': slug,
                    'category': cat_objs[cat_name],
                    'price': price,
                    'stock': stock,
                    'description': description,
                    'available': True,
                },
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created product: {name}'))

            # Attach image if missing and a local file exists
            if not product.image:
                candidates = list(media_dir.glob(f'{slug}*.jpg')) + list(media_dir.glob(f'{slug}.jpg'))
                if candidates:
                    with open(candidates[0], 'rb') as f:
                        product.image.save(f'{slug}.jpg', File(f), save=True)
                    self.stdout.write(self.style.SUCCESS(f'  + image for {name}'))

        self.stdout.write(
            self.style.SUCCESS(
                'Done seeding sample data. Run "python manage.py runserver" and browse the shop.'
            )
        )
