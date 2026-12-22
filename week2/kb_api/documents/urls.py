from django.urls import path
from . import views

urlpatterns = [
    path(
        'documents/unoptimized/',
        views.document_list_unoptimized,
        name='document_list_unoptimized'
    ),
    path(
        'documents/optimized/',
        views.document_list_optimized,
        name='document_list_optimized'
    ),
]