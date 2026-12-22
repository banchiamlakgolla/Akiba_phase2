from django.shortcuts import render
from .models import Document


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