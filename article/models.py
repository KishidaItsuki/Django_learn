from django.db import models
from django.utils.translation import gettext_lazy as _
from author.models import Author

import uuid

class Tag(models.Model):
    """記事のタグを管理するモデル"""

    id = models.UUIDField(_("uuid"), primary_key=True, unique=True, editable=False, default=uuid.uuid4)
    
    name = models.CharField(_("タグ名"), max_length=20, unique=True)
    
    created_at = models.DateTimeField(_("登録日時"), auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "tags"
        verbose_name = verbose_name_plural = "タグ"

class Article(models.Model):
    """記事モデル"""

    # idフィールド（プライマリキー）
    id = models.UUIDField(
        _("uuid"),
        primary_key=True,
        unique=True,
        editable=False,
        default=uuid.uuid4
    )

    title = models.CharField(
        _("タイトル"),
        max_length=50
    )

    content = models.TextField(
        _("コンテンツ"),
        max_length=3000
    )

    # author_idフィールド authorsテーブルとarticlesテーブルを1対多の関係で結びつける ※カラム名に"_id"が自動で付与される
    author = models.ForeignKey(
        Author,
        verbose_name=_("著者"),
        on_delete=models.CASCADE,
        related_name="author"
    )

    created_at = models.DateTimeField(
        _("登録日"),
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        _("更新日"),
        auto_now=True
    )

    tag = models.ManyToManyField(Tag, verbose_name=_("記事タグ"), related_name="tags", blank=True)

    def __str__(self) -> str:
        """オブジェクトを記事のタイトルに変換して返す"""
        return self.title
    class Meta:
        db_table = "articles"
        verbose_name = verbose_name_plural = "記事"

