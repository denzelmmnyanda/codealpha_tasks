from django.test import TestCase
from django.urls import reverse
from .models import Category, Product


class ShopModelTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Books', slug='books')
        self.product = Product.objects.create(
            category=self.category,
            name='Test Book',
            slug='test-book',
            price=9.99,
            stock=5,
            available=True,
        )

    def test_product_str(self):
        self.assertEqual(str(self.product), 'Test Book')

    def test_product_absolute_url(self):
        self.assertEqual(self.product.get_absolute_url(), reverse('shop:product_detail', args=['test-book']))


class ShopViewTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Books', slug='books')
        self.product = Product.objects.create(
            category=self.category,
            name='Test Book',
            slug='test-book',
            price=9.99,
            stock=5,
            available=True,
        )

    def test_product_list_status_code(self):
        response = self.client.get(reverse('shop:product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Book')

    def test_product_detail_status_code(self):
        response = self.client.get(reverse('shop:product_detail', args=['test-book']))
        self.assertEqual(response.status_code, 200)

    def test_search_filters_results(self):
        Product.objects.create(
            category=self.category, name='Other Item', slug='other-item',
            price=5.00, stock=1, available=True
        )
        response = self.client.get(reverse('shop:product_list'), {'q': 'Test'})
        self.assertContains(response, 'Test Book')
        self.assertNotContains(response, 'Other Item')

    def test_unavailable_product_returns_404(self):
        self.product.available = False
        self.product.save()
        response = self.client.get(reverse('shop:product_detail', args=['test-book']))
        self.assertEqual(response.status_code, 404)
