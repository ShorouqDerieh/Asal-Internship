from django.test import SimpleTestCase
class BookViewsTests(SimpleTestCase):
    def test_missing_book_returns_404(self):
        self.assertEqual(self.client.get("/books/99/").status_code,404)