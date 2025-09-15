"""
Django admin customization.
"""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _

from core import models


class UserAdmin(BaseUserAdmin):
    """Define the admin pages for users."""

    ordering = ['id']
    list_display = ['email', 'name']
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        (_('Personal Info'), {'fields': ('name', 'passage_id')}),
        (
            _('Permissions'),
            {
                'fields': (
                    'is_active',
                    'is_staff',
                    'is_superuser',
                )
            },
        ),
        (_('Important dates'), {'fields': ('last_login',)}),
        (_('Groups'), {'fields': ('groups',)}),
        (_('User Permissions'), {'fields': ('user_permissions',)}),
    )
    readonly_fields = ['last_login']
    add_fieldsets = (
        (
            None,
            {
                'classes': ('wide',),
                'fields': (
                    'email',
                    'password1',
                    'password2',
                    'name',
                    'is_active',
                    'is_staff',
                    'is_superuser',
                ),
            },
        ),
    )


@admin.register(models.Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    """Admin configuration for Purchase model."""
    
    list_display = [
        'nome', 'sobrenome', 'email', 'telefone', 
        'cidade', 'estado', 'created_at'
    ]
    list_filter = ['estado', 'cidade', 'created_at']
    search_fields = ['nome', 'sobrenome', 'email', 'telefone', 'cidade']
    readonly_fields = ['created_at', 'updated_at', 'endereco_completo']
    
    fieldsets = (
        ('Informações Pessoais', {
            'fields': ('nome', 'sobrenome', 'email', 'telefone')
        }),
        ('Endereço', {
            'fields': ('cep', 'rua', 'numero', 'complemento', 'bairro', 'cidade', 'estado')
        }),
        ('Sistema', {
            'fields': ('user', 'created_at', 'updated_at', 'endereco_completo'),
            'classes': ('collapse',)
        }),
    )
    
    def endereco_completo(self, obj):
        """Display complete address in admin."""
        return obj.endereco_completo
    endereco_completo.short_description = 'Endereço Completo'


admin.site.register(models.User, UserAdmin)
