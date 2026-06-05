from django.urls import path

from . import views  # 同階層にある views.py をインポート

app_name = "article"  # 名前空間の設定

urlpatterns = [
    # http://localhost:8000/にアクセスした際のルーティングを設定
    path("", view=views.ArticleListView.as_view(), name="list"),
    path("create/", view=views.ArticleCreateView.as_view(), name="create"),  # 追加
    path("create/complete/", view=views.ArticleCreateCompleteView.as_view(), name="create-complete"),  # 追加
    path("<uuid:pk>/", view=views.ArticleDetailView.as_view(), name="detail"),  # 追加
    path("<uuid:pk>/edit/", view=views.ArticleUpdateView.as_view(), name="update"),  # 追加
    path("<uuid:pk>/edit/complete/", view=views.ArticleUpdateCompleteView.as_view(), name="update-complete"),  # 追加
    path("<uuid:pk>/delete/", view=views.ArticleDeleteView.as_view(), name="delete"),
]
