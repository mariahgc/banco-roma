"""
Purchase model for Roma Beauty backend.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _
from .user import User


class Purchase(models.Model):
    """Purchase model for storing customer purchase information."""
    
    # Customer information
    nome = models.CharField(max_length=100, verbose_name=_('Nome'), help_text=_('Nome do cliente'))
    sobrenome = models.CharField(max_length=100, verbose_name=_('Sobrenome'), help_text=_('Sobrenome do cliente'))
    email = models.EmailField(verbose_name=_('Email'), help_text=_('Email do cliente'))
    telefone = models.CharField(max_length=20, verbose_name=_('Telefone'), help_text=_('Telefone do cliente'))
    
    # Address information
    cep = models.CharField(max_length=10, verbose_name=_('CEP'), help_text=_('Código postal'))
    rua = models.CharField(max_length=200, verbose_name=_('Rua'), help_text=_('Nome da rua'))
    bairro = models.CharField(max_length=100, verbose_name=_('Bairro'), help_text=_('Nome do bairro'))
    cidade = models.CharField(max_length=100, verbose_name=_('Cidade'), help_text=_('Nome da cidade'))
    estado = models.CharField(max_length=2, verbose_name=_('Estado'), help_text=_('Sigla do estado (UF)'))
    numero = models.CharField(max_length=10, verbose_name=_('Número'), help_text=_('Número da residência'))
    complemento = models.CharField(max_length=100, blank=True, null=True, verbose_name=_('Complemento'), help_text=_('Complemento do endereço'))
    
    # System fields
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, verbose_name=_('Usuário'), help_text=_('Usuário associado à compra'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Criado em'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('Atualizado em'))
    
    class Meta:
        verbose_name = 'Compra'
        verbose_name_plural = 'Compras'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.nome} {self.sobrenome} - {self.email}"
    
    @property
    def endereco_completo(self):
        """Returns the complete address as a string."""
        endereco = f"{self.rua}, {self.numero}"
        if self.complemento:
            endereco += f", {self.complemento}"
        endereco += f" - {self.bairro}, {self.cidade}/{self.estado} - CEP: {self.cep}"
        return endereco
