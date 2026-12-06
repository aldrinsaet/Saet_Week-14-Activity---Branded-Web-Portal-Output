from django.test import TestCase
from django.urls import reverse

PAGES = ['home', 'about', 'events', 'contact']


class SharedLayoutTests(TestCase):
    """Every page must inherit the shared layout from base.html."""

    def test_all_pages_load_and_use_base_template(self):
        for name in PAGES:
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, 'base.html')
                self.assertTemplateUsed(response, f'{name}.html')

    def test_shared_header_footer_and_css_link(self):
        for name in PAGES:
            with self.subTest(page=name):
                html = self.client.get(reverse(name)).content.decode()
                self.assertIn('Sampaguita Lounge</span>', html)    # header
                self.assertIn('&copy; 2026', html)                  # footer
                self.assertIn('/static/css/style.css', html)        # {% static %}

    def test_active_nav_link_marked(self):
        html = self.client.get(reverse('about')).content.decode()
        self.assertEqual(html.count('aria-current="page"'), 1)
