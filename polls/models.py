from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Poll(models.Model):
    """Anket modeli"""
    title = models.CharField(max_length=200, verbose_name="Başlıq")
    description = models.TextField(blank=True, verbose_name="Təsviri")
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name="polls", verbose_name="Yaradancı")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaradılma Tarixi")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yenilənmə Tarixi")
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    allow_multiple_votes = models.BooleanField(default=False, verbose_name="Birçok Seslendirməyə İcinə Ver")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Anket"
        verbose_name_plural = "Anketlər"
    
    def __str__(self):
        return self.title
    
    def get_total_votes(self):
        """Toplam seslendirmə sayısını al"""
        return sum(choice.votes.count() for choice in self.choices.all())


class Choice(models.Model):
    """Anket seçiməsi modeli"""
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name="choices", verbose_name="Anket")
    text = models.CharField(max_length=200, verbose_name="Seçim Mətni")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaradılma Tarixi")
    
    class Meta:
        verbose_name = "Seçim"
        verbose_name_plural = "Seçimlər"
    
    def __str__(self):
        return self.text
    
    def get_vote_count(self):
        """Seçim üçün seslendirmə sayısını al"""
        return self.votes.count()
    
    def get_vote_percentage(self):
        """Seçim üçün seslendirmə fəizini hesabla"""
        total_votes = self.poll.get_total_votes()
        if total_votes == 0:
            return 0
        return (self.votes.count() / total_votes) * 100


class Vote(models.Model):
    """Seslendirmə modeli"""
    choice = models.ForeignKey(Choice, on_delete=models.CASCADE, related_name="votes", verbose_name="Seçim")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="votes", verbose_name="İstifadəçi")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaradılma Tarixi")
    
    class Meta:
        unique_together = ('choice', 'user')
        verbose_name = "Seslendirmə"
        verbose_name_plural = "Seslendirmələr"
    
    def __str__(self):
        return f"{self.user.username} - {self.choice.text}"
