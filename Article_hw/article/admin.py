from django.http import HttpResponse
from django.contrib import admin
from .models import Tag, Article
import csv


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'color']

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'views', 'likes', 'is_featured', 'published_at']
    list_filter = ['is_featured', 'published_at', 'author', 'tags']
    search_fields = ['title', 'content']
    list_editable = ['is_featured']
    filter_horizontal = ['tags']
    readonly_fields = ['views', 'likes']
    actions = ['featured', 'reset_views', 'export_articles']

@admin.action(descrioption='Масове позначення статей як featured')
def featured(self, request, queryset):
    queryset.update(is_featured=True)

@admin.action(description='скидання лічильника переглядів')
def reset_views(self, request, queryset):
    queryset.update(views=0)

@admin.action(description='Експорт обраних статей')
def export_articles(self,request, queryset):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="articles.csv"'

    writer = csv.writer(response)
    writerow = ['title', 'author', 'views', 'likes', 'featured', 'published at']

    for article in queryset:
        writer.writerow([
            article.title,
            article.author.username,
            article.views,
            article.likes,
            article.is_featured,
            article.published_at
        ])
    return response


