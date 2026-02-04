from django.contrib import admin
from django.urls import path
from core.views import home
from employee.views import promotion_check
from captcha.views import captcha_view
from calculator.views import calculate_view
from magazine.views import magazine_view
from book.views import book_home, book_metadata, book_reviews, book_publisher
from formatter.views import formatter_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('student/', home),
    path('employee/', promotion_check, name='promotion_check'),
    path('captcha/', captcha_view, name='captcha'),
    path('calculate/', calculate_view, name='calculate'),
    path('magazine/', magazine_view, name='magazine'),
    path('book/', book_home, name='book_home'),
    path('book/metadata/', book_metadata, name='book_metadata'),
    path('book/reviews/', book_reviews, name='book_reviews'),
    path('book/publisher/', book_publisher, name='book_publisher'),
    path('formatter/', formatter_view, name='formatter'),
]
