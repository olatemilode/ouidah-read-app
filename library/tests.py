from django.test import TestCase

from django.test import TestCase
from models import Book, Member

Class LoanTests(TestCase):
    def setUp(self):
        User.objects.create_user(username="ada", password="Ouidah1234!", email="ada@example.com")
        Member.objects.create(name="Ada Obi", email="ada@example.com")
        Book.objects.create(title="Things Fall Apart", author="Chinua Achebe")
        self.loan = Loan.objects.create(member=self.member, book=self.book)
        self.client.login(username="ada", password="Ouidah1234!")

    def test_full_book_cannot_be_on_loan(self):
        response = self.client.post(
            "/api/book/",   
            {"class_id": self.full_book.id},
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "This class is full")
