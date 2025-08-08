from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import *

# Register your models here.
class AdminAccount(UserAdmin):
    list_display = ('first_name', 'last_name', 'username', 'email', 'phone_number', 'last_login',  'date_joined', 'is_active' )
    list_display_links = ('email', 'first_name', 'last_name')
    readonly_fields = ('last_login', 'date_joined')
    ordering = ('date_joined',)


    filter_horizontal = ()
    list_filter = ()
    fieldsets = ()

# class AdminHomework(admin.ModelAdmin):
#     list_display = ('user', 'title', 'subject', 'description', 'due', 'is_finish')

# class AdminTodo(admin.ModelAdmin):
#     list_display = ('user', 'title', 'is_finished')



admin.site.register(Account, AdminAccount)
