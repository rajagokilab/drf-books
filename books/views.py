from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated


from .models import Book
from .serializers import BookSerializer
from .permissions import OnlyAdminCanDelete


# books/views.py

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().order_by("-id")  # <- use existing field
    serializer_class = BookSerializer
