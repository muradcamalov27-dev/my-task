from rest_framework import serializers
from .models import Article, Comment, Like, Favorite
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')

class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    
    class Meta:
        model = Comment
        fields = ('id', 'article', 'author', 'content', 'created_at', 'updated_at', 'is_approved')
        read_only_fields = ('created_at', 'updated_at')

class LikeSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Like
        fields = ('id', 'article', 'user', 'created_at')
        read_only_fields = ('created_at',)

class FavoriteSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Favorite
        fields = ('id', 'article', 'user', 'created_at')
        read_only_fields = ('created_at',)

class ArticleSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    likes = LikeSerializer(many=True, read_only=True)
    favorites = FavoriteSerializer(many=True, read_only=True)
    likes_count = serializers.SerializerMethodField()
    favorites_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Article
        fields = ('id', 'title', 'content', 'author', 'created_at', 'updated_at', 
                  'image', 'read_count', 'about', 'comments', 'likes', 'favorites',
                  'likes_count', 'favorites_count', 'comments_count')
        read_only_fields = ('created_at', 'updated_at', 'read_count')
    
    def get_likes_count(self, obj):
        return obj.likes.count()
    
    def get_favorites_count(self, obj):
        return obj.favorites.count()
    
    def get_comments_count(self, obj):
        return obj.comments.filter(is_approved=True).count()

class ArticleListSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    likes_count = serializers.SerializerMethodField()
    favorites_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Article
        fields = ('id', 'title', 'author', 'created_at', 'image', 
                  'read_count', 'likes_count', 'favorites_count', 'comments_count')
    
    def get_likes_count(self, obj):
        return obj.likes.count()
    
    def get_favorites_count(self, obj):
        return obj.favorites.count()
    
    def get_comments_count(self, obj):
        return obj.comments.filter(is_approved=True).count()
