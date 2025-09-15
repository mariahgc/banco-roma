"""
Purchase serializer for Roma Beauty backend.
"""

from rest_framework.serializers import ModelSerializer
from core.models import Purchase


class PurchaseSerializer(ModelSerializer):
    """Serializer for Purchase model."""
    
    class Meta:
        model = Purchase
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')
        
    def validate_cep(self, value):
        """Validate CEP format."""
        import re
        # Remove any non-digit characters
        cep = re.sub(r'\D', '', value)
        if len(cep) != 8:
            raise serializers.ValidationError("CEP deve conter exatamente 8 dígitos.")
        return cep
    
    def validate_estado(self, value):
        """Validate estado (UF) format."""
        if len(value) != 2:
            raise serializers.ValidationError("Estado deve conter exatamente 2 caracteres (UF).")
        return value.upper()


class PurchaseCreateSerializer(ModelSerializer):
    """Serializer for creating purchases with minimal required fields."""
    
    class Meta:
        model = Purchase
        fields = [
            'nome', 'sobrenome', 'email', 'telefone',
            'cep', 'rua', 'bairro', 'cidade', 'estado', 
            'numero', 'complemento'
        ]
        
    def validate_cep(self, value):
        """Validate CEP format."""
        import re
        cep = re.sub(r'\D', '', value)
        if len(cep) != 8:
            raise serializers.ValidationError("CEP deve conter exatamente 8 dígitos.")
        return cep
    
    def validate_estado(self, value):
        """Validate estado (UF) format."""
        if len(value) != 2:
            raise serializers.ValidationError("Estado deve conter exatamente 2 caracteres (UF).")
        return value.upper()
