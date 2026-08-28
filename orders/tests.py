from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from shop.models import Category, Product
from .models import Order, OrderItem

User = get_user_model()


class OrderFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='shopper', password='testpass123')
        self.category = Category.objects.create(name='Books', slug='books')
        self.product = Product.objects.create(
            category=self.category, name='Test Book', slug='test-book',
            price=10.00, stock=3, available=True,
        )

    def test_checkout_requires_login(self):
        response = self.client.get(reverse('orders:order_create'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)

    def test_full_order_flow_decrements_stock(self):
        self.client.login(username='shopper', password='testpass123')
        self.client.post(reverse('cart:cart_add', args=[self.product.id]), {
            'quantity': 2, 'override': False
        })
        response = self.client.post(reverse('orders:order_create'), {
            'first_name': 'Jane', 'last_name': 'Doe', 'email': 'jane@example.com',
            'address': '123 Main St', 'postal_code': '00000', 'city': 'Testville',
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(OrderItem.objects.first().quantity, 2)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 1)

    def test_empty_cart_redirects_to_shop(self):
        self.client.login(username='shopper', password='testpass123')
        response = self.client.get(reverse('orders:order_create'))
        self.assertRedirects(response, reverse('shop:product_list'))
