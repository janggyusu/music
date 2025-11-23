from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                       # 홈 화면
    path('songs/', views.song_list, name='song_list'),        # 전체 곡 리스트
    path('song/<int:song_id>/', views.song_detail, name='song_detail'),  # 곡 상세 페이지
    path('liked/', views.liked_songs, name='liked_songs'),    # 좋아요 표시한 음악
    path('browse/', views.browse, name='browse'),             # 둘러보기
    path('library/', views.library, name='library'),          # 보관함
    path('search/', views.search, name='search'),             # 검색
]
