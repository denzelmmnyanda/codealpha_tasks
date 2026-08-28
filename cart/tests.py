from django.test import TestCase
from django.urls import reverse
from shop.models import Category, Product


class CartViewTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Books', slug='books')
        self.product = Product.objects.create(
            category=self.category, name='Test Book', slug='test-book',
            price=9.99, stock=5, available=True,
        )

    def test_add_to_cart(self):
        self.client.post(reverse('cart:cart_add', args=[self.product.id]), {
            'quantity': 2, 'override': False
        })
        response = self.client.get(reverse('cart:cart_detail'))
        self.assertContains(response, 'Test Book')

    def test_cannot_add_more_than_stock(self):
        self.client.post(reverse('cart:cart_add', args=[self.product.id]), {
            'quantity': 10, 'override': True
        })
        session = self.client.session
        cart = session.get('cart', {})
        self.assertEqual(cart[str(self.product.id)]['quantity'], self.product.stock)

    def test_remove_from_cart(self):
        self.client.post(reverse('cart:cart_add', args=[self.product.id]), {
            'quantity': 1, 'override': False
        })
        self.client.post(reverse('cart:cart_remove', args=[self.product.id]))
        session = self.client.session
        self.assertNotIn(str(self.product.id), session.get('cart', {}))
