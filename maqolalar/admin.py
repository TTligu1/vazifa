from django.contrib import admin
from .models import Maqola


@admin.register(Maqola)
class MaqolaAdmin(admin.ModelAdmin):
    list_display = ('sarlavha', 'muallif', 'korishlar', 'chop_etilgan', 'sana')
    list_filter = ('chop_etilgan',)
    search_fields = ('sarlavha', 'muallif')