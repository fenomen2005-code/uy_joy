from django.contrib import admin
from .models import Uy


@admin.register(Uy)
class UyAdmin(admin.ModelAdmin):
    list_display = ('sarlavha', 'tuman', 'turi', 'narx', 'maydon', 'tasdiqlangan')
    list_editable = ('tasdiqlangan',)
    list_filter = ('turi', 'tuman', 'tasdiqlangan')
    search_fields = ('sarlavha', 'manzil')
    fieldsets = (
        ('Asosiy', {'fields': ('sarlavha', 'turi', 'tuman', 'manzil')}),
        ('Xususiyatlari', {'fields': ('xonalar_soni', 'maydon', 'narx')}),
        ('Rasm va tavsif', {'fields': ('rasm', 'tavsif')}),
        ('Egasi va holati', {'fields': ('egasi', 'tasdiqlangan')}),
    )