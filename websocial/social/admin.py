from django.contrib import admin
from .models import *

# Register your models here.
class AdminCategory(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('category_name',) }
    # list_display = ('category_name', 'slug')
    # admin.site.register(Category, AdminCategory)
    list_display = ('category_name', 'slug', 'description', 'image')

# class AdminHomework(admin.ModelAdmin):
#     list_display = ('user', 'title', 'subject', 'description', 'due', 'is_finish')

# class AdminTodo(admin.ModelAdmin):
#     list_display = ('user', 'title', 'is_finished')



admin.site.register(Category, AdminCategory)
# admin.site.register(Homework, AdminHomework)
# admin.site.register(Todo, AdminTodo)
