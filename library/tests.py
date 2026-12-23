from django.test import TestCase

from django.test import TestCase
from models. import Book, Member, Loan

Class LoanTests(TestCase):
    def setUp(self):
        User.objects.create_user(username="ada", password="Ouidah1234!", email="ada@example.com")
        Member.objects.create(name="Ada Obi", email="ada@example.com")
        Book.objects.create(title="Things Fall Apart", author="Chinua Achebe")
        self.loan = Loan.objects.create(member=self.member, book=self.book)
        self.client.login(username="ada", password="Ouidah1234!")
