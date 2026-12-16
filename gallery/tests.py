from django.contrib.staticfiles import finders
from django.test import Client, SimpleTestCase
from django.urls import reverse

from .data import PAINTINGS
from .views import GENRE_COOKIE


class GalleryTests(SimpleTestCase):
    def setUp(self):
        self.url = reverse("gallery:catalog")

    def test_catalog_and_artwork_assets(self):
        response = self.client.get(self.url)
        self.assertEqual(response.context["paintings"], PAINTINGS)
        self.assertIsNotNone(finders.find("gallery/style.css"))
        for work in PAINTINGS:
            self.assertIsNotNone(finders.find(work["image"]))
            detail_url = reverse("gallery:painting", args=[work["slug"]])
            self.assertContains(self.client.get(detail_url), work["title"])

    def test_genre_cookie_filters_future_requests(self):
        response = self.client.post(self.url, {"genre": "still-life"})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/#collection")
        cookie = response.cookies[GENRE_COOKIE]
        self.assertEqual(cookie.value, "still-life")
        self.assertEqual(int(cookie["max-age"]), 30 * 24 * 60 * 60)
        self.assertTrue(cookie["httponly"])
        response = self.client.get(self.url)
        self.assertEqual([work["slug"] for work in response.context["paintings"]], ["basket-of-apples", "fruit"])
        self.assertEqual(response.context["form"]["genre"].value(), "still-life")

    def test_all_genres_restores_full_catalog(self):
        self.client.post(self.url, {"genre": "portrait"})
        self.client.post(self.url, {"genre": "all"})
        self.assertEqual(self.client.get(self.url).context["paintings"], PAINTINGS)

    def test_invalid_post_preserves_saved_genre(self):
        self.client.cookies[GENRE_COOKIE] = "landscape"
        response = self.client.post(self.url, {"genre": "unknown"})
        self.assertEqual(response.status_code, 400)
        self.assertNotIn(GENRE_COOKIE, response.cookies)
        self.assertEqual(self.client.cookies[GENRE_COOKIE].value, "landscape")

    def test_invalid_cookie_shows_all_and_unknown_painting_returns_404(self):
        self.client.cookies[GENRE_COOKIE] = "unknown"
        self.assertEqual(self.client.get(self.url).context["paintings"], PAINTINGS)
        self.assertEqual(self.client.get(reverse("gallery:painting", args=["unknown"])).status_code, 404)

    def test_form_requires_valid_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        self.assertEqual(client.post(self.url, {"genre": "portrait"}).status_code, 403)
        token = client.get(self.url).cookies["csrftoken"].value
        response = client.post(self.url, {"genre": "portrait", "csrfmiddlewaretoken": token})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.cookies[GENRE_COOKIE].value, "portrait")
