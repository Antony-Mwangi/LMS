from django.urls import path
from  .views import (
    AuthorList, AuthorDetail,
    BookList, BookDetail,
    BorrowerList, BorrowerDetail, BorrowBookView, ReturnBookView, BorrowerHistoryView
)

urlpatterns = [
    #Authors
    path("authors/", AuthorList.as_view(), name="author-list"),
    path("authors/<int:pk>/", BookDetail.as_view(), name="book-detail"),
    
    #Books
    path("books/", BookList.as_view(), name="book-list"),
    path("books/<int:pk>/", BookDetail.as_view(), name="book-detail"),
    
    #Borrowers
    path("borrowers/", BorrowerList.as_view(), name="borrower-list"),
    path("borrowers/<int:pk>/", BorrowerDetail.as_view(), name="borrower-detail"),
    
    #Borrower Records
    path("borrow/", BorrowBookView.as_view(), name="borrow-book"), 
    path("return/<int:pk>/", ReturnBookView.as_view(), name="return-book"),
    path("borrower/<int:borrower_id>/history", BorrowerHistoryView.as_view(), name="borrower-history"),
]
