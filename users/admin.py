from django.contrib import admin
from .models import UserProfile

from django.contrib.auth.admin import UserAdmin
from django.forms import Textarea, TextInput

# Register your models here.

class UserAdminConfig(UserAdmin):
    
    search_fields = ('email', 'user_name', 'first_name')
    ordering = ('-start_date',)
    list_display = ('email', 'user_name', 'first_name', 'is_active', 'is_staff')


admin.site.register(UserProfile, UserAdminConfig)