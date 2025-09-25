from django.db import models
from django.contrib.auth.models import User
from datetime import date

class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True ,null=True)
    
    def __str__(self):
     return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE )
    total_copies = models.IntegerField()
    available_copies = models.IntegerField()
    
    def __str__(self):
     return self.title

class Borrower(models.Model): #Extends Djangos user so each borrower logs in.
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank = True)
    
    def __str__(self):
        return self.user.username
    
class BorrowRecord(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrower = models.ForeignKey( Borrower, on_delete=models.CASCADE)
    borrow_date = models.DateField(auto_now_add=True)
    due_date = models.DateField()
    return_date  = models.DateField(blank=True, null=True)
    returned = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.book.title} borrowed by {self.borrower.user.username}"
    
    
    def calculate_fine(self):
        if self.returned and self.return_date and self.return_date > self.due_date:
            days_late = (self.return_date - self.due_date).days
            return days_late * 1
        return 0