from django.shortcuts import render
from .models import Document, Category, Tag
from rest_framework import viewsets
from .serializers import DocumentSerializer, CategorySerializer, TagSerializer
from .filters import DocumentFilter
from .pagination import DocumentPagination


def document_list_unoptimized(request):
    documents = Document.objects.all()[:20]

    return render(
        request,
        'documents/document_list.html',
        {'documents': documents}
    )


def document_list_optimized(request):
    documents = Document.objects.select_related(
        'author', 'category'
    ).prefetch_related(
        'tags'
    )[:20]

    return render(
        request,
        'documents/document_list.html',
        {'documents': documents}
    )


class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

    filterset_class = DocumentFilter
    search_fields = ['title', 'body', 'tags__name']
    ordering_fields = ['title', 'created_at', 'views']
    ordering = ['-created_at']
    pagination_class = DocumentPagination


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
