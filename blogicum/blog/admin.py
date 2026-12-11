"""Настройки приложения blog в панели администратора."""
from django.contrib import admin

from .models import Category, Comment, Location, Post


class CommentInline(admin.TabularInline):
    """Комментарии на странице публикации."""

    model = Comment
    extra = 0


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Админка публикаций."""

    list_display = (
        'title',
        'pub_date',
        'author',
        'category',
        'location',
        'is_published',
    )
    list_editable = ('is_published',)
    list_filter = ('is_published', 'category', 'location')
    search_fields = ('title', 'text')
    inlines = (CommentInline,)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Админка категорий."""

    list_display = ('title', 'slug', 'is_published')
    list_editable = ('is_published',)
    search_fields = ('title', 'slug')


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    """Админка местоположений."""

    list_display = ('name', 'is_published')
    list_editable = ('is_published',)
    search_fields = ('name',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Админка комментариев."""

    list_display = ('post', 'author', 'created_at')
    list_filter = ('author',)
    search_fields = ('text',)
