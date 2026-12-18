from django.contrib import admin
from .models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'contact', 'address')
    search_fields = ('name', 'email', 'contact')
    list_per_page = 10
# Register your models here.
