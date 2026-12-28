
import random

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils.text import slugify

from documents.models import Category, Tag, Document


class Command(BaseCommand):
    help = 'Seed the database with sample knowledge base data'

    def handle(self, *args, **options):
        random.seed(42)

        User = get_user_model()

        # 1. Create categories
        category_data = {
            'Programming': 'Articles about programming languages and coding.',
            'Web Development': 'Articles about frontend and backend web development.',
            'Database': 'Articles about database design and management.',
            'Software Engineering': 'Articles about software development practices.',
            'DevOps': 'Articles about deployment, automation, and infrastructure.',
        }

        categories = []

        for name, description in category_data.items():
            category, created = Category.objects.get_or_create(
                name=name,
                defaults={'description': description}
            )
            categories.append(category)

        # 2. Create tags
        tag_names = [
            'Python', 'Django', 'JavaScript', 'React', 'SQL',
            'PostgreSQL', 'API', 'Backend', 'Frontend', 'Git'
        ]

        tags = []

        for name in tag_names:
            tag, created = Tag.objects.get_or_create(name=name)
            tags.append(tag)

        # 3. Create authors if needed
        authors = list(User.objects.all().order_by('id'))

        for number in range(1, 5):
            if len(authors) >= 5:
                break

            username = 'test_author_' + str(number)

            author, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': username + '@example.com',
                    'is_staff': False,
                    'is_superuser': False,
                }
            )

            if created:
                author.set_unusable_password()
                author.save()

            if author not in authors:
                authors.append(author)

        # 4. Generate 1,000 documents
        documents = []

        for number in range(1, 1001):
            category = random.choice(categories)
            author = random.choice(authors)

            title = 'Knowledge Base Article ' + str(number)
            slug = 'knowledge-base-article-' + str(number)

            document, created = Document.objects.get_or_create(
                slug=slug,
                defaults={
                    'title': title,
                    'body': (
                        'This is sample knowledge base content for article '
                        + str(number) + '. It covers '
                        + category.name + ' and related technical topics.'
                    ),
                    'author': author,
                    'category': category,
                    'is_published': random.choice([True, False]),
                    'views': random.randint(0, 5000),
                }
            )

            if created:
                documents.append(document)

        # 5. Assign multiple tags
        for document in documents:
            selected_tags = random.sample(tags, random.randint(1, 3))
            document.tags.add(*selected_tags)

        self.stdout.write(
            self.style.SUCCESS(
                'Database seeding completed successfully!'
            )
        )

        self.stdout.write('Authors: ' + str(User.objects.count()))
        self.stdout.write('Categories: ' + str(Category.objects.count()))
        self.stdout.write('Tags: ' + str(Tag.objects.count()))
        self.stdout.write('Documents: ' + str(Document.objects.count()))
