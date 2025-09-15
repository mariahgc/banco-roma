#!/usr/bin/env python
"""
Script to seed sample purchase data for testing.
"""

import os
import sys
import django
from datetime import datetime

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')
django.setup()

from core.models import Purchase

def create_sample_purchases():
    """Create sample purchase data for testing."""
    
    sample_purchases = [
        {
            'nome': 'Maria',
            'sobrenome': 'Silva',
            'email': 'maria.silva@email.com',
            'telefone': '(11) 99999-1234',
            'cep': '01310-100',
            'rua': 'Avenida Paulista',
            'numero': '1000',
            'complemento': 'Apto 101',
            'bairro': 'Bela Vista',
            'cidade': 'São Paulo',
            'estado': 'SP'
        },
        {
            'nome': 'Ana',
            'sobrenome': 'Costa',
            'email': 'ana.costa@email.com',
            'telefone': '(21) 98888-5678',
            'cep': '22071-900',
            'rua': 'Avenida Atlântica',
            'numero': '500',
            'complemento': '',
            'bairro': 'Copacabana',
            'cidade': 'Rio de Janeiro',
            'estado': 'RJ'
        },
        {
            'nome': 'Carla',
            'sobrenome': 'Oliveira',
            'email': 'carla.oliveira@email.com',
            'telefone': '(31) 97777-9012',
            'cep': '30112-000',
            'rua': 'Rua da Bahia',
            'numero': '1200',
            'complemento': 'Loja 5',
            'bairro': 'Centro',
            'cidade': 'Belo Horizonte',
            'estado': 'MG'
        }
    ]
    
    print("🔄 Criando dados de exemplo para compras...")
    
    created_count = 0
    for purchase_data in sample_purchases:
        purchase, created = Purchase.objects.get_or_create(
            email=purchase_data['email'],
            defaults=purchase_data
        )
        
        if created:
            created_count += 1
            print(f"✅ Compra criada: {purchase.nome} {purchase.sobrenome}")
        else:
            print(f"ℹ️  Compra já existe: {purchase.nome} {purchase.sobrenome}")
    
    print(f"\n🎉 {created_count} compras de exemplo criadas!")
    print(f"📊 Total de compras no banco: {Purchase.objects.count()}")

if __name__ == '__main__':
    create_sample_purchases()
