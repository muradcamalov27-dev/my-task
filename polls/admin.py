from django.contrib import admin
from .models import Poll, Choice, Vote

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 1

@admin.register(Poll)
class PollAdmin(admin.ModelAdmin):
    list_display = ('title', 'creator', 'created_at', 'is_active', 'total_votes')
    list_filter = ('created_at', 'is_active', 'creator')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [ChoiceInline]
    fieldsets = (
        ('Əsas Məlumat', {
            'fields': ('title', 'description', 'creator')
        }),
        ('Ayarlar', {
            'fields': ('is_active', 'allow_multiple_votes')
        }),
        ('Tarixlər', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def total_votes(self, obj):
        return obj.get_total_votes()
    total_votes.short_description = 'Toplam Seslendirmə'


@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ('text', 'poll', 'vote_count', 'vote_percentage')
    list_filter = ('poll', 'created_at')
    search_fields = ('text', 'poll__title')
    readonly_fields = ('created_at',)
    
    def vote_count(self, obj):
        return obj.get_vote_count()
    vote_count.short_description = 'Seslendirmə Sayısı'
    
    def vote_percentage(self, obj):
        return f"{obj.get_vote_percentage():.2f}%"
    vote_percentage.short_description = 'Seslendirmə Fəizi'


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ('user', 'choice', 'created_at')
    list_filter = ('created_at', 'choice__poll')
    search_fields = ('user__username', 'choice__text')
    readonly_fields = ('created_at',)
