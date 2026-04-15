from django.contrib import admin
from .models import User

class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('email', 'first_name', 'last_name', 'is_active', 'is_staff')
    
    search_fields = ('email', 'first_name', 'last_name')
    
    list_filter = ('is_active', 'is_staff', 'is_superuser')
    
    ordering = ('email',)

admin.site.register(User, CustomUserAdmin)