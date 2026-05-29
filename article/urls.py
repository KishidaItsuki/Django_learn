from django.urls import path

from . import views  # 同階層にある views.py をインポート

app_name = "article"  # 名前空間の設定

urlpatterns = [
    # http://localhost:8000/にアクセスした際のルーティングを設定
    path("", view=views.ArticleListView.as_view(), name="list"),
]
