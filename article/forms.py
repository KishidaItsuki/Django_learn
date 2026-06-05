from django.shortcuts import render

from django import forms

from django.http import Http404, HttpResponse
from django.views import View
from .models import Article

class ArticleForm(forms.ModelForm):
    """記事入力フォーム"""

    class Meta:
        model = Article
        
        fields = ["title", "content", "tag"]  # フォームで使用するフィールドを指定

        # 入力フォームのスタイリング
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "タイトルを入力してください"}),
            "content": forms.Textarea(attrs={"class": "form-control", "placeholder": "内容を入力してください"}),
            "tag": forms.SelectMultiple(  # tagフィールドのスタイリング
                attrs={
                    "class": "form-select",
                }
            ),
        }

