from .models import Author, Book, Borrower, BorrowRecord
#in views you query the database using these models eg Book.objects.all() fetches all books from the database
from .serializers import AuthorSerializer, BookSerializer, BorrowerSerializer, BorrowRecordSerializer
#Every view that returns JSON or accepts API input needs a serializer
from rest_framework import generics
from django.utils import timezone
from rest_framework.permissions import IsAuthenticated


#Author views: goal is to list all authors and retrieve one author

class AuthorList(generics.ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [IsAuthenticated]
    
class AuthorDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [IsAuthenticated]
    
#Book View: goal is to list all books, retrieve one book
class BookList(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

class BookDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]
    

#Borrower Views: list all borrowers, retrieve borrower details.
class BorrowerList(generics.ListCreateAPIView):
      queryset = Borrower.objects.all()
      serializer_class = BorrowerSerializer
      permission_classes = [IsAuthenticated]
      
class BorrowerDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Borrower.objects.all()
    serializer_class  = BorrowerSerializer
    permission_classes = [IsAuthenticated]
    


#BorrowRecord Views:goal is to borrow a book, return a book, view borrower history, calculate fines

#Borrow a book
class BorrowBookView(generics.CreateAPIView):
    queryset = BorrowRecord.objects.all()
    serializer_class = BorrowRecordSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializers):
        book = serializers.validated_data['book']
        
        #Decrease available copies
        if book.available_copies > 0:
            book.available_copies -= 1
            book.save()
        else:
           raise serializers.ValidationError("No copies available to borrow") 
        
        if BorrowRecord.objects.filter(book=book, borrower__user=self.request.user, returned=False).exists():
           raise serializers.ValidationError("You already borrowed this book and haven't returned it yet.")

        #set due_date to 14 days from today
        due_date = timezone.now().date() + timezone.timedelta(days=14)
        
        #save borrow record
        serializers.save(due_date=due_date, borrow_date = timezone.now().date(), returned=False)

#Return a book
class ReturnBookView(generics.UpdateAPIView):
   queryset = BorrowRecord.objects.all()
   serializer_class = BorrowRecordSerializer
   
   def perform_update(self, serializer):
       borrow_record = serializer.instance   
       book = borrow_record.book
       
       #mark as returned
       borrow_record.returned = True
       borrow_record.return_date = timezone.now().date()
       borrow_record.save()
       
       #Increase book available copies
       book.available_copies += 1
       book.save()  

#borrower history /list fines too
class BorrowerHistoryView(generics.ListAPIView):
    serializer_class = BorrowRecordSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return BorrowRecord.objects.filter(borrower__user=self.request.user)
