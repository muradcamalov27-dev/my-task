from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Article(models.Model):
    """Məqalə modeli"""
    title = models.CharField(max_length=200, verbose_name="Başlıq")
    content = models.TextField(verbose_name="Məzmun")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="articles", verbose_name="Müəllif")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaradılma Tarixi")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yenilənmə Tarixi")
    image = models.ImageField(upload_to='articles/', null=True, blank=True, verbose_name="Şəkil")
    read_count = models.IntegerField(default=0, verbose_name="Okunma Sayısı")
    about = models.TextField(blank=True, null=True, verbose_name="Hakkında")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Məqalə"
        verbose_name_plural = "Məqalələr"
    
    def __str__(self):
        return self.title
    
    def increment_read_count(self):
        """Okunma sayısını artırmaq"""
        self.read_count += 1
        self.save()


class Comment(models.Model):
    """Yorum modeli"""
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="comments", verbose_name="Məqalə")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments", verbose_name="Müəllif")
    content = models.TextField(verbose_name="Məzmun")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaradılma Tarixi")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yenilənmə Tarixi")
    is_approved = models.BooleanField(default=True, verbose_name="Təsdiq Edildi")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Yorum"
        verbose_name_plural = "Yorumlar"
    
    def __str__(self):
        return f"{self.author.username} - {self.article.title}"


class Like(models.Model):
    """Beğeni modeli"""
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="likes", verbose_name="Məqalə")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="likes", verbose_name="İstifadəçi")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaradılma Tarixi")
    
    class Meta:
        unique_together = ('article', 'user')
        verbose_name = "Beğeni"
        verbose_name_plural = "Beğenilər"
    
    def __str__(self):
        return f"{self.user.username} - {self.article.title}"


class Favorite(models.Model):
    """Favori modeli"""
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="favorites", verbose_name="Məqalə")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="favorites", verbose_name="İstifadəçi")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaradılma Tarixi")
    
    class Meta:
        unique_together = ('article', 'user')
        verbose_name = "Favori"
        verbose_name_plural = "Favorilər"
    
    def __str__(self):
        return f"{self.user.username} - {self.article.title}"
