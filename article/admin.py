from django.contrib import admin
from .models import Article
from .models import Tag

class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
    search_fields = ('title', 'content')
    ordering = ("-created_at",)
    list_filter = ("author",)
    list_per_page = 5

class TagAdmin(admin.ModelAdmin):
    # タグ名フィールドを表示
    list_display = ("name",)
    # 登録日時の降順に並び替え
    ordering = ("-created_at",)
    # タグ名で検索
    search_fields = ("name",)

admin.site.register(Article, ArticleAdmin)
admin.site.register(Tag, TagAdmin)

