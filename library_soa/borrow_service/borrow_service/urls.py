from django.contrib import admin
from django.urls import path, include
from borrows import views




urlpatterns = [
    
    path('api/borrows/', views.borrow_book, name='borrow_book'),  # Cập nhật đúng đường dẫn
    path('health/', views.health_check, name='health_check'),
    
]