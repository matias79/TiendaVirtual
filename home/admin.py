from django.contrib import admin

from catalogo.models import Juego

# Register your models here.
@admin.register(Juego)
class JuegoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'plataforma', 'precio')