from rest_framework import serializers
from .models import Poll, Choice, Vote
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')

class VoteSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Vote
        fields = ('id', 'choice', 'user', 'created_at')
        read_only_fields = ('created_at',)

class ChoiceSerializer(serializers.ModelSerializer):
    votes = VoteSerializer(many=True, read_only=True)
    vote_count = serializers.SerializerMethodField()
    vote_percentage = serializers.SerializerMethodField()
    
    class Meta:
        model = Choice
        fields = ('id', 'poll', 'text', 'created_at', 'votes', 'vote_count', 'vote_percentage')
        read_only_fields = ('created_at',)
    
    def get_vote_count(self, obj):
        return obj.get_vote_count()
    
    def get_vote_percentage(self, obj):
        return obj.get_vote_percentage()

class PollSerializer(serializers.ModelSerializer):
    creator = UserSerializer(read_only=True)
    choices = ChoiceSerializer(many=True, read_only=True)
    total_votes = serializers.SerializerMethodField()
    
    class Meta:
        model = Poll
        fields = ('id', 'title', 'description', 'creator', 'created_at', 'updated_at',
                  'is_active', 'allow_multiple_votes', 'choices', 'total_votes')
        read_only_fields = ('created_at', 'updated_at')
    
    def get_total_votes(self, obj):
        return obj.get_total_votes()

class PollListSerializer(serializers.ModelSerializer):
    creator = UserSerializer(read_only=True)
    choices_count = serializers.SerializerMethodField()
    total_votes = serializers.SerializerMethodField()
    
    class Meta:
        model = Poll
        fields = ('id', 'title', 'creator', 'created_at', 'is_active', 'choices_count', 'total_votes')
    
    def get_choices_count(self, obj):
        return obj.choices.count()
    
    def get_total_votes(self, obj):
        return obj.get_total_votes()
