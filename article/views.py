from django.shortcuts import render

from django.http import Http404, HttpResponse
from django.views import View
from .models import Article
from .forms import ArticleForm
from django.views.generic import CreateView, ListView, TemplateView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy


class ArticleListView(ListView):
    """記事一覧ビュー"""

    # def get(self, request):
    #     return HttpResponse("<h1>Hello World</h1>")

    model = Article
    queryset = Article.objects.order_by("-created_at")  # 登録日の降順で記事を取得
    template_name = "article/article_list.html"
    context_object_name = "articles"  # テンプレート内で使用する変数名
    paginate_by = 10  # 1ページあたりの記事数


class ArticleCreateView(LoginRequiredMixin, CreateView):
    """記事投稿ビュー"""

    form_class = ArticleForm
    template_name = "article/article_create.html"
    success_url = reverse_lazy("article:create-complete")

    def form_valid(self, form):
        """フォームのバリデーションが成功した際の処理"""

        article = form.save(commit=False)  # フォームから記事オブジェクトを作成（保存はしない）
        article.author = self.request.user  # ログインユーザーを記事の著者として設定
        article.save()  # 記事オブジェクトを保存

        # 中間テーブルに保存 ← 追加
        tags = form.cleaned_data["tag"]
        for tag in tags:
            article.tag.add(tag.id)


        return super().form_valid(form)  # フォームのバリデーションが成功した際の処理を呼び出す
    
class ArticleCreateCompleteView(LoginRequiredMixin, TemplateView):
    """記事投稿完了ビュー"""

    template_name = "article/article_create_complete.html"

class ArticleDetailView(LoginRequiredMixin, DetailView):
    """記事詳細ビュー"""

    model = Article
    template_name = "article/article_detail.html"
    context_object_name = "article"

class ArticleUpdateView(LoginRequiredMixin, UpdateView):
    """記事編集ビュー"""

    model = Article
    form_class = ArticleForm
    template_name = "article/article_update.html"

    def get_success_url(self):
        """記事編集完了後のリダイレクト先URLを返す"""
        return reverse_lazy("article:update-complete", kwargs={"pk": self.object.pk})
    
    def get_object(self, queryset=None):
        """現在ログインしているユーザーでない場合、404エラーを発生させる"""

        article = super().get_object(queryset)
        if article.author != self.request.user:
            raise Http404()
        return article
    
class ArticleUpdateCompleteView(LoginRequiredMixin, TemplateView):
    """記事編集完了ビュー"""

    template_name = "article/article_update_complete.html"

    def get_context_data(self, **kwargs):
        """記事のID（pk）をコンテキストに追加し、テンプレートで使用できるようにする"""

        context = super().get_context_data(**kwargs)
        context["pk"] = self.kwargs["pk"]
        return context
    
class ArticleDeleteView(LoginRequiredMixin, DeleteView):
    """記事削除ビュー"""

    model = Article
    template_name = "article/article_delete.html"
    success_url = reverse_lazy("article:list")

    def get_object(self, queryset=None):
        """現在ログインしているユーザーでない場合、404エラーを発生させる"""

        article = super().get_object(queryset)
        if article.author != self.request.user:
            raise Http404()
        return article