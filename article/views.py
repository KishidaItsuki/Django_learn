from django.shortcuts import render

from django.http import Http404, HttpResponse
from django.views import View


class ArticleListView(View):
    """トップページを表示するビュー"""

    def get(self, request):
        return HttpResponse("<h1>Hello World</h1>")