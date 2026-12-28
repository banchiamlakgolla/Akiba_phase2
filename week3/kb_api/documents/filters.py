import django_filters
from .models import Document


class DocumentFilter(django_filters.FilterSet):
    min_views = django_filters.NumberFilter(
        field_name='views',
        lookup_expr='gte'
    )

    tag = django_filters.NumberFilter(
        field_name='tags__id',
        lookup_expr='exact'
    )

    class Meta:
        model = Document
        fields = ['category', 'is_published']