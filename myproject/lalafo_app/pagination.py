from rest_framework.pagination import PageNumberPagination


class  CategoryPagination(PageNumberPagination):
    page_size = 1



class  ProductPagination(PageNumberPagination):
    page_size = 2
