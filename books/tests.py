# books/tests.py
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase
from datetime import date


from .models import Book


User = get_user_model()


class BookAPITests(APITestCase):
    def setUp(self):
# Users
        self.admin = User.objects.create_user(username="admin", password="adminpass", is_staff=True)
        self.user = User.objects.create_user(username="user", password="userpass")


# Tokens
        self.admin_token = Token.objects.create(user=self.admin)
        self.user_token = Token.objects.create(user=self.user)


# Sample book
        self.book = Book.objects.create(
title="Django for APIs",
author="William S."
)


# Endpoints
        self.list_url = reverse("book-list")
        self.detail_url = reverse("book-detail", kwargs={"pk": self.book.pk})


# ---------- Auth helpers ----------
def auth(self, token):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")


def clear_auth(self):
        self.client.credentials() # removes headers


# ---------- GET tests ----------
def test_get_books_list_authenticated(self):
        self.auth(self.user_token.key)
        resp = self.client.get(self.list_url)
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(resp.data), 1)


def test_get_books_detail_authenticated(self):
        self.auth(self.user_token.key)
        resp = self.client.get(self.detail_url)
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.data["id"], self.book.id)


# ---------- POST test ----------
def test_create_book_authenticated(self):
    self.auth(self.user_token.key)
    payload = {
"title": "Clean Code",
"author": "Robert C. Martin",
"published_date": date(2008, 8, 1).isoformat(),
}
    resp = self.client.post(self.list_url, payload, format="json")
    self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
    self.assertEqual(Book.objects.count(), 2)
    self.assertEqual(resp.data["title"], "Clean Code")


# ---------- PUT test ----------
def test_update_book_authenticated(self):
    self.auth(self.user_token.key)
payload = {
"title": "Django for APIs (2nd)",
"author": "William S.",
"published_date": None,
}