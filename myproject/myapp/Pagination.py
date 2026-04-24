from rest_framework.pagination import CursorPagination

class cursorpage(CursorPagination):
    page_size = 3
    ordering = ['price']
    