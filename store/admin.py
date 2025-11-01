from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','kind','price_cents','is_active','created_at')
    list_filter  = ('kind','is_active')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name','description')
