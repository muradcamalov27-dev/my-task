from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from .models import Article, Comment, Like, Favorite
from .serializers import (
    ArticleSerializer, ArticleListSerializer, CommentSerializer,
    LikeSerializer, FavoriteSerializer
)

class ArticleViewSet(viewsets.ModelViewSet):
    """Məqalə ViewSet"""
    queryset = Article.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ArticleListSerializer
        return ArticleSerializer
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
    
    @action(detail=True, methods=['post'])
    def increment_read_count(self, request, pk=None):
        """Okunma sayısını artırmaq"""
        article = self.get_object()
        article.increment_read_count()
        return Response({'read_count': article.read_count})
    
    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        """Məqaləni beğenmek"""
        article = self.get_object()
        like, created = Like.objects.get_or_create(article=article, user=request.user)
        
        if not created:
            like.delete()
            return Response({'status': 'like removed', 'likes_count': article.likes.count()})
        
        return Response({'status': 'liked', 'likes_count': article.likes.count()})
    
    @action(detail=True, methods=['post'])
    def favorite(self, request, pk=None):
        """Məqaləni favoriyə əlavə etmək"""
        article = self.get_object()
        favorite, created = Favorite.objects.get_or_create(article=article, user=request.user)
        
        if not created:
            favorite.delete()
            return Response({'status': 'favorite removed', 'favorites_count': article.favorites.count()})
        
        return Response({'status': 'favorited', 'favorites_count': article.favorites.count()})
    
    @action(detail=True, methods=['get'])
    def comments(self, request, pk=None):
        """Məqalənin yorumlarını almaq"""
        article = self.get_object()
        comments = article.comments.filter(is_approved=True)
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_comment(self, request, pk=None):
        """Məqaləyə yorum əlavə etmək"""
        article = self.get_object()
        serializer = CommentSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save(article=article, author=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CommentViewSet(viewsets.ModelViewSet):
    """Yorum ViewSet"""
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class LikeViewSet(viewsets.ModelViewSet):
    """Beğeni ViewSet"""
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class FavoriteViewSet(viewsets.ModelViewSet):
    """Favori ViewSet"""
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
