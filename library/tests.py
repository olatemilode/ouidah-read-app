import json
from django.contrib.auth.models import User
from django.test import TestCase

from .models import Book, Member

class LoanTests(TestCase):
    def setUp(self):
        User.objects.create_user(username="ada", password="Ouidah1234!", email="ada@example.com")
        Member.objects.create(name="Ada Obi", email="ada@example.com")
        Book.objects.create(title="Things Fall Apart", author="Chinua Achebe")
        self.book = Book.objects.get(title="Things Fall Apart")
        self.client.login(username="ada", password="Ouidah1234!")

    def test_full_book_cannot_be_on_loan(self):
        response = self.client.post(
            "/api/loan/",
            data=json.dumps(
                {"mem_id": self.member.id, "book_id": self.book.id}
            ),
            content_type="application/json",
        )
    
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "This book is already on loan")
