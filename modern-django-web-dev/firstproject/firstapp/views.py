import sqlite3

from .models import Book
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse


def index(request):
    return render(request, 'index.html')


def about(request):
    return HttpResponse("<h2>Know more about FirstApp.</h2>")


def user(request, name):
    return HttpResponse(f"<h2>Hello, {name}. Welcome to the home page of FirstApp.</h2>")


def books(request):
    conn=sqlite3.connect("mydata.sqlite3")

    try: 
        cur = conn.cursor()
        cur.execute("SELECT * FROM Books" )
        books = cur.fetchall()

    finally: 
        conn.close()
    
    return HttpResponse(str(books))


def book(request, id):
    book = get_object_or_404(Book, id=id)

    context = {'book': book}

    return render(request, 'book.html', context)


def books(request):
    books = Book.objects.all()
    context = {'books': books}
    return render(request, 'list_books.html', context)


def getbook(request):
    context={}
    return render(request, "bookform.html", context)