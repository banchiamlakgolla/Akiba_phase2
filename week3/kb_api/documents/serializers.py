from rest_framework import serializers
from .models import Category, Tag, Document


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category

        fields = [
            'id',
            'name',
            'description',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
        ]


class TagSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tag

        fields = [
            'id',
            'name',
        ]

        read_only_fields = [
            'id',
        ]


class DocumentSerializer(serializers.ModelSerializer):

    author = serializers.StringRelatedField(read_only=True)

    body = serializers.CharField(allow_blank=True)

    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        allow_null=True,
        required=False
    )

    tags = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(),
        many=True,
        required=False
    )

    class Meta:
        model = Document

        fields = [
            'id',
            'title',
            'slug',
            'body',
            'author',
            'category',
            'tags',
            'is_published',
            'views',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'author',
            'views',
            'created_at',
            'updated_at',
        ]

    def validate_title(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError(
                "Title must contain at least 5 characters."
            )

        return value

    def validate(self, attrs):
        is_published = attrs.get(
            'is_published',
            self.instance.is_published if self.instance else False
        )

        body = attrs.get(
            'body',
            self.instance.body if self.instance else ''
        )

        if is_published and not body.strip():
            raise serializers.ValidationError({
                'body': 'Document body is required when publishing.'
            })

        return attrs
