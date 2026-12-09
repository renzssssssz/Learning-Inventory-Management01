from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'LIM')
        self.assertContains(response, 'Home')
        self.assertContains(response, 'About')
        self.assertContains(response, 'Contact')
        self.assertContains(response, 'table-responsive')
        self.assertContains(response, 'table-striped')
        self.assertContains(response, 'gallery-grid')
        self.assertEqual(response.content.count(b'<tr><th scope="row">LR-'), 5)
        self.assertEqual(response.content.count(b'<figure class="gallery-card">'), 6)

    def test_contact_page_loads_with_form(self):
        response = self.client.get(reverse('contact'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, reverse('contact'))
        self.assertContains(response, 'name="name"')
        self.assertContains(response, 'name="email"')
        self.assertContains(response, 'name="message"')
