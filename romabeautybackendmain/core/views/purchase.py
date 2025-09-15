"""
Purchase views for Roma Beauty backend.
"""

from rest_framework import status, filters
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend

from core.models import Purchase
from core.serializers import PurchaseSerializer, PurchaseCreateSerializer


class PurchaseViewSet(ModelViewSet):
    """ViewSet for Purchase model with full CRUD operations."""
    
    queryset = Purchase.objects.all().order_by('-created_at')
    serializer_class = PurchaseSerializer
    permission_classes = [AllowAny]  # Allow anonymous purchases
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['cidade', 'estado', 'created_at']
    search_fields = ['nome', 'sobrenome', 'email', 'telefone', 'cidade']
    ordering_fields = ['created_at', 'nome', 'cidade']
    
    def get_serializer_class(self):
        """Return appropriate serializer based on action."""
        if self.action == 'create':
            return PurchaseCreateSerializer
        return PurchaseSerializer
    
    def perform_create(self, serializer):
        """Associate purchase with authenticated user if available."""
        if self.request.user.is_authenticated:
            serializer.save(user=self.request.user)
        else:
            serializer.save()
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_purchases(self, request):
        """Return purchases for the current authenticated user."""
        user_purchases = self.queryset.filter(user=request.user)
        page = self.paginate_queryset(user_purchases)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(user_purchases, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def by_city(self, request):
        """Get purchases grouped by city."""
        city = request.query_params.get('city', None)
        if city:
            purchases = self.queryset.filter(cidade__icontains=city)
            page = self.paginate_queryset(purchases)
            if page is not None:
                serializer = self.get_serializer(page, many=True)
                return self.get_paginated_response(serializer.data)
            
            serializer = self.get_serializer(purchases, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(
            {"error": "Parâmetro 'city' é obrigatório"}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=True, methods=['get'])
    def address_info(self, request, pk=None):
        """Get complete address information for a purchase."""
        purchase = self.get_object()
        address_data = {
            'endereco_completo': purchase.endereco_completo,
            'cep': purchase.cep,
            'rua': purchase.rua,
            'numero': purchase.numero,
            'complemento': purchase.complemento,
            'bairro': purchase.bairro,
            'cidade': purchase.cidade,
            'estado': purchase.estado,
        }
        return Response(address_data, status=status.HTTP_200_OK)
