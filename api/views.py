from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .serializers import (PersonSerializer, EraSerializer, QuoteSerializer, InfluenceSerializer, WorkSerializer, CategorySerializer)
from encyclopedia.models import Person, Era, Quote, Influence
from gallery.models import Work, Category
from .permissions import IsOwnerOrEditorOrReadOnly


class PersonViewSet(viewsets.ModelViewSet):
    queryset = Person.objects.all()
    serializer_class = PersonSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrEditorOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['nationality', 'era', 'created_by']
    search_fields = ['first_name', 'last_name', 'short_bio']
    ordering_fields = ['last_name', 'birth_year', 'created_at', 'updated_at']


class EraViewSet(viewsets.ModelViewSet):
    queryset = Era.objects.all()
    serializer_class = EraSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrEditorOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['start_year', 'end_year', 'name', 'created_at']


class QuoteViewSet(viewsets.ModelViewSet):
    queryset = Quote.objects.all()
    serializer_class = QuoteSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrEditorOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['person', 'created_by']
    search_fields = ['text', 'source']
    ordering_fields = ['id', 'created_at', 'updated_at']


class InfluenceViewSet(viewsets.ModelViewSet):
    queryset = Influence.objects.all()
    serializer_class = InfluenceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrEditorOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['influencer', 'influenced']
    search_fields = ['description']
    ordering_fields = ['id', 'created_at']


class WorkViewSet(viewsets.ModelViewSet):
    queryset = Work.objects.all()
    serializer_class = WorkSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrEditorOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['person', 'categories', 'is_masterpiece', 'created_by']
    search_fields = ['title', 'description']
    ordering_fields = ['year_created', 'title', 'created_at']


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrEditorOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_at']
