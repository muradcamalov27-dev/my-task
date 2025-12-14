from django.contrib import admin
from .models import Article, Comment, Like, Favorite

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at', 'read_count', 'likes_count')
    list_filter = ('created_at', 'author')
    search_fields = ('title', 'content')
    readonly_fields = ('read_count', 'created_at', 'updated_at')
    fieldsets = (
        ('Əsas Məlumat', {
            'fields': ('title', 'content', 'author', 'image')
        }),
        ('Hakkında', {
            'fields': ('about',)
        }),
        ('İstatistika', {
            'fields': ('read_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def likes_count(self, obj):
        return obj.likes.count()
    likes_count.short_description = 'Beğeni Sayısı'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'article', 'created_at', 'is_approved')
    list_filter = ('created_at', 'is_approved', 'article')
    search_fields = ('content', 'author__username')
    readonly_fields = ('created_at', 'updated_at')
    actions = ['approve_comments', 'disapprove_comments']
    
    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)
    approve_comments.short_description = 'Seçilmiş yorumları təsdiq et'
    
    def disapprove_comments(self, request, queryset):
        queryset.update(is_approved=False)
    disapprove_comments.short_description = 'Seçilmiş yorumları rədd et'


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('user', 'article', 'created_at')
    list_filter = ('created_at', 'article')
    search_fields = ('user__username', 'article__title')
    readonly_fields = ('created_at',)


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'article', 'created_at')
    list_filter = ('created_at', 'article')
    search_fields = ('user__username', 'article__title')
    readonly_fields = ('created_at',)
