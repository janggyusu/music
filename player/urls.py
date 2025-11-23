from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                       # 홈 화면
    path('songs/', views.song_list, name='song_list'),        # 전체 곡 리스트
    path('song/<int:song_id>/', views.song_detail, name='song_detail'),  # 곡 상세 페이지
]
