from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter
from .views import DocumentViewSet, CategoryViewSet, TagViewSet

router = DefaultRouter()
router.register('api/documents', DocumentViewSet)
router.register('api/categories', CategoryViewSet)
router.register('api/tags', TagViewSet)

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

urlpatterns += router.urls