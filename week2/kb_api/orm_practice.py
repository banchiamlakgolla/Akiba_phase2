from django.db.models import Q, F, Count, Avg, Sum
from documents.models import Document, Category, Tag
from django.contrib.auth import get_user_model
from django.test import RequestFactory
from django.db import connection
from django.test.utils import CaptureQueriesContext
from documents.views import (
    document_list_unoptimized,
    document_list_optimized
)

User = get_user_model()

print("\n1. Total documents:")
print(Document.objects.count())

print("\n2. Published documents:")
print(Document.objects.filter(is_published=True).count())

print("\n3. Documents with more than 100 views:")
print(Document.objects.filter(views__gt=100).count())

print("\n4. Documents with Python in the title:")
print(Document.objects.filter(title__icontains="Python").count())

print("\n5. Top 5 documents by views:")
top_documents = Document.objects.order_by("-views")[:5]

for document in top_documents:
    print(document.title, "-", document.views, "views")
    

print("\n6. Published documents with at least 1000 views:")
result = Document.objects.filter(
    Q(is_published=True) & Q(views__gte=1000)
)
print("Count:", result.count())

print("\n7. Documents with either Python or Django in the title:")
result = Document.objects.filter(
    Q(title__icontains="Python") | Q(title__icontains="Django")
)
print("Count:", result.count())

print("\n8. Document statistics:")
stats = Document.objects.aggregate(
    total=Count("id"),
    average_views=Avg("views"),
    total_views=Sum("views")
)
print(stats)

print("\n9. Categories with document counts:")
categories = Category.objects.annotate(
    document_count=Count("documents")
).order_by("-document_count")

for category in categories:
    print(category.name, "-", category.document_count)
    

factory = RequestFactory()

request = factory.get('/documents/unoptimized/')

with CaptureQueriesContext(connection) as queries:
    response = document_list_unoptimized(request)

print("\nUnoptimized query count:", len(queries))

request = factory.get('/documents/optimized/')

with CaptureQueriesContext(connection) as queries:
    response = document_list_optimized(request)

print("Optimized query count:", len(queries))    