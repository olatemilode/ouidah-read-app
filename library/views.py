import json 
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.views.decorators.csrf import csrf_exempt
from .models import Book, Member, Loan

def book_list(request):
    books = list(Book.objects.values())
    return JsonResponse({"books": books})

@csrf_exempt
def borrow_book(request):
    if request.method !="POST":
        return JsonResponse({"message":"Method not allowed"}, status=405)

    data = json.loads(request.body)

    try:
        member = Member.objects.get(id=data["member_id"]).first()
        book = Book.objects.get(id=data["book_id"]).first()
    except (Member.DoesNotExist, Book.DoesNotExist):
        return JsonResponse({"message":"Member or Book not found"}, status=404)
    if not book.available:
        return JsonResponse({"message":"This book is already on loan"}, status=400)


    Loan.objects.create(member=member, book=book)
    book.available= False
    book.save()
    return JsonResponse({"message":"Borrowed"}, status=201)

@csrf_exempt
def login_view(request):
    if request.method != "POST":
        return JsonResponse({"error": "Use POST"}, status=405)

    data = json.loads(request.body)
    user = authenticate(request, username=data["username"], password=data["password"])

    if user is None:
        return JsonResponse({"error": "Wrong username or password"}, status=401)
    login(request, user)
    return JsonResponse({"message": "Logged in", "username": user.username, "is_staff": user.is_staff})

    return JsonResponse({"message": "Borrowed", "available": book.available}, status=201)

    if not request.user.is_authenticated:
        return JsonResponse({"error": "Please log in first"}, status=401)

    data = json.loads(request.body)

    try:
        member = Member.objects.get(email=request.user.email)
        book = Book.objects.get(id=data["book_id"])
    except (Member.DoesNotExist, Book.DoesNotExist):
        return JsonResponse({"error": "Member or Book not found"}, status=404)

def loan_member_list(request):
    if not request.user.is_staff:
        return JsonResponse({"error": "Staff only"}, status=403)

    loan_member_list = list(Loan.objects.values("id", "member__name", "book__title"))
    return JsonResponse({"loans": loan_member_list})
