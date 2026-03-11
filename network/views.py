from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import NetworkNode, Product, Contact
from . import serializers


class NetworkNodeViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы со звеньями сети
    """
    queryset = NetworkNode.objects.select_related(
        'contacts', 'supplier'
    ).prefetch_related('products').all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = {
        'contacts__country': ['exact'],
        'level': ['exact'],
        'contacts__city': ['exact', 'icontains'],
    }
    search_fields = ['name', 'contacts__city', 'contacts__country']
    ordering_fields = ['name', 'level', 'debt', 'created_at']

    def get_serializer_class(self):
        if self.action == 'list':
            return serializers.NetworkNodeListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return serializers.NetworkNodeCreateSerializer
        return serializers.NetworkNodeDetailSerializer

    def update(self, request, *args, **kwargs):
        """Запрет обновления поля debt"""
        if 'debt' in request.data:
            return Response(
                {"detail": "Обновление поля задолженности запрещено"},
                status=status.HTTP_400_BAD_REQUEST
            )
        return super().update(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        """Запрет частичного обновления поля debt"""
        if 'debt' in request.data:
            return Response(
                {"detail": "Обновление поля задолженности запрещено"},
                status=status.HTTP_400_BAD_REQUEST
            )
        return super().partial_update(request, *args, **kwargs)

    @action(detail=True, methods=['get'])
    def suppliers(self, request, pk=None):
        """Получить информацию о поставщике"""
        node = self.get_object()
        if node.supplier:
            serializer = self.get_serializer(node.supplier)
            return Response(serializer.data)
        return Response(
            {"detail": "У этого звена нет поставщика"},
            status=status.HTTP_404_NOT_FOUND
        )

    @action(detail=True, methods=['get'])
    def clients(self, request, pk=None):
        """Получить список клиентов"""
        node = self.get_object()
        clients = node.clients.all()
        serializer = serializers.NetworkNodeListSerializer(clients, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def clear_debt(self, request, pk=None):
        """Очистить задолженность перед поставщиком"""
        node = self.get_object()
        node.debt = 0
        node.save()
        return Response(
            {"detail": "Задолженность успешно очищена"},
            status=status.HTTP_200_OK
        )


class ProductViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы с продуктами
    """
    queryset = Product.objects.all()
    serializer_class = serializers.ProductSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'model']
    ordering_fields = ['name', 'release_date']


class ContactViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы с контактами
    """
    queryset = Contact.objects.all()
    serializer_class = serializers.ContactSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['country', 'city']
    search_fields = ['email', 'country', 'city']