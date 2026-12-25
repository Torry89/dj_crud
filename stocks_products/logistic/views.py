from rest_framework.viewsets import ModelViewSet

from logistic.models import Product, Stock
from logistic.serializers import ProductSerializer, StockSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
from rest_framework import filters



class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [SearchFilter,OrderingFilter]
    search_fields = ['title', 'description']  # при необходимости добавьте параметры фильтрации
    ordering_fields = ['title','id']  # при необходимости добав

class StockViewSet(ModelViewSet):
    queryset = Stock.objects.prefetch_related('positions__product')
    serializer_class = StockSerializer
    filter_backends = [DjangoFilterBackend,OrderingFilter]
    filterset_fields = ['positions__product']  # при необходимости добавьте
    ordering_fields = ['id','address']  # при необходимости добавьте
    # при необходимости добавьте параметры фильтрации
    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.query_params.get('positions__product'):
            qs = qs.distinct()
        return qs