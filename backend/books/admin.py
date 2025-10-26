from django.contrib import admin
from .models import Category, Book


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['pk', 'category_name']
    list_display_links = ['pk', 'category_name']
    ordering = ['pk']
    prepopulated_fields = {'category_slug': ['category_name']}


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['pk', 'title', 'author', 'category', 'published_date']
    list_display_links = ['pk', 'title']
    search_fields = ['title', 'author']
    list_filter = ['category', 'author']
    list_per_page = 5
