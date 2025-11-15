from django.db import models
from django.contrib.auth.models import User  # Tham chiếu tới User model
from books.models import Book 

class BorrowRecord(models.Model):
    """Model cho Borrow Service"""
    STATUS_CHOICES = [
        ('borrowed', 'Borrowed'),
        ('returned', 'Returned'),
        ('overdue', 'Overdue'),
    ]
    
    user_id = models.IntegerField()  # Tham chiếu tới người dùng
    book_id = models.IntegerField()  # Tham chiếu tới sách
    borrow_date = models.DateTimeField()
    due_date = models.DateTimeField()
    return_date = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='borrowed')
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'borrow_records'
        app_label = 'borrow_service'
