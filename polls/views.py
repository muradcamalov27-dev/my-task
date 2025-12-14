from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from .models import Poll, Choice, Vote
from .serializers import PollSerializer, PollListSerializer, ChoiceSerializer, VoteSerializer

class PollViewSet(viewsets.ModelViewSet):
    """Anket ViewSet"""
    queryset = Poll.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return PollListSerializer
        return PollSerializer
    
    def perform_create(self, serializer):
        serializer.save(creator=self.request.user)
    
    @action(detail=True, methods=['post'])
    def vote(self, request, pk=None):
        """Anketdə seslendirmə vermek"""
        poll = self.get_object()
        choice_id = request.data.get('choice_id')
        
        try:
            choice = Choice.objects.get(id=choice_id, poll=poll)
        except Choice.DoesNotExist:
            return Response({'error': 'Seçim tapilmadi'}, status=status.HTTP_404_NOT_FOUND)
        
        # Birçok seslendirməyə izin verilməyibə öncəki seslendirmələri sil
        if not poll.allow_multiple_votes:
            Vote.objects.filter(choice__poll=poll, user=request.user).delete()
        
        vote, created = Vote.objects.get_or_create(choice=choice, user=request.user)
        
        if not created:
            return Response({'error': 'Bu seçimə artiq seslendirmə verdiniz'}, status=status.HTTP_400_BAD_REQUEST)
        
        return Response({
            'status': 'voted',
            'total_votes': poll.get_total_votes(),
            'choice': ChoiceSerializer(choice).data
        })
    
    @action(detail=True, methods=['get'])
    def results(self, request, pk=None):
        """Anketin nəticələrini almaq"""
        poll = self.get_object()
        serializer = PollSerializer(poll)
        return Response(serializer.data)

class ChoiceViewSet(viewsets.ModelViewSet):
    """Seçim ViewSet"""
    queryset = Choice.objects.all()
    serializer_class = ChoiceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class VoteViewSet(viewsets.ModelViewSet):
    """Seslendirmə ViewSet"""
    queryset = Vote.objects.all()
    serializer_class = VoteSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
