#!/usr/bin/env python
"""
Script to create and run migrations for the Purchase model.
"""

import os
import sys
import django

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')
django.setup()

from django.core.management import execute_from_command_line

def create_and_run_migrations():
    """Create and run migrations for the Purchase model."""
    
    print("🔄 Criando migrações para o modelo Purchase...")
    
    # Create migrations
    try:
        execute_from_command_line(['manage.py', 'makemigrations', 'core'])
        print("✅ Migrações criadas com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao criar migrações: {e}")
        return False
    
    # Run migrations
    try:
        execute_from_command_line(['manage.py', 'migrate'])
        print("✅ Migrações aplicadas com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao aplicar migrações: {e}")
        return False
    
    print("\n🎉 Tabela de compras criada e pronta para uso!")
    print("\n📋 Endpoints disponíveis:")
    print("  GET    /api/compras/           - Listar todas as compras")
    print("  POST   /api/compras/           - Criar nova compra")
    print("  GET    /api/compras/{id}/      - Obter compra específica")
    print("  PUT    /api/compras/{id}/      - Atualizar compra")
    print("  DELETE /api/compras/{id}/      - Deletar compra")
    print("  GET    /api/compras/my_purchases/ - Compras do usuário logado")
    print("  GET    /api/compras/by_city/?city=São Paulo - Compras por cidade")
    print("  GET    /api/compras/{id}/address_info/ - Info completa do endereço")
    
    return True

if __name__ == '__main__':
    create_and_run_migrations()
