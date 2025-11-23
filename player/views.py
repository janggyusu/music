from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Count, Q
from .models import Song, Likes, PlayHistory, Artist, Album, User


# ==============================
# 메인 홈 화면 (유튜브뮤직 / 멜론 스타일)
# ==============================
def home(request):

    # 인기곡 (조회수 높은 순)
    top_songs = Song.objects.order_by('-view_count')[:10]

    # 최신 발매곡
    latest_songs = Song.objects.order_by('-release_date')[:10]

    # 인기 아티스트
    artists = Artist.objects.all()[:10]

    return render(request, "player/home.html", {
        "top_songs": top_songs,
        "latest_songs": latest_songs,
        "artists": artists,
    })


# ==============================
# 전체 곡 리스트
# ==============================
def song_list(request):
    songs = Song.objects.all().order_by("id")
    return render(request, "player/song_list.html", {"songs": songs})


# ==============================
# 곡 상세 페이지 (플레이어)
# ==============================
def song_detail(request, song_id):
    song = get_object_or_404(Song, id=song_id)

    # 조회수 증가
    song.view_count += 1
    song.save()

    # 이전/다음 곡 계산
    songs = list(Song.objects.order_by('id'))
    idx = next((i for i, s in enumerate(songs) if s.id == song.id), 0)

    prev_song = songs[idx - 1] if idx > 0 else None
    next_song = songs[idx + 1] if idx < len(songs) - 1 else None

    # 좋아요 여부 확인
    liked = Likes.objects.filter(user_id=1, song=song).exists()
    likes_count = Likes.objects.filter(song=song).count()

    # 좋아요 토글 처리
    if request.method == "POST" and "toggle_like" in request.POST:
        obj, created = Likes.objects.get_or_create(user_id=1, song=song)
        if not created:
            obj.delete()
        return redirect('song_detail', song_id=song.id)

    # 최근 재생 저장(Log)
    PlayHistory.objects.create(user_id=1, song=song)

    # 전체 곡 갯수 → 셔플에 이용
    songs_count = Song.objects.count()

    return render(request, "player/song_detail.html", {
        "song": song,
        "prev_song": prev_song,
        "next_song": next_song,
        "likes_count": likes_count,
        "liked": liked,
        "songs_count": songs_count,
    })


# ==============================
# 좋아요 표시한 음악 페이지
# ==============================
def liked_songs(request):
    # 현재 사용자(임시로 user_id=1)가 좋아요한 곡들
    liked_songs = Song.objects.filter(likes__user_id=1).order_by('-likes__id')
    
    return render(request, "player/liked_songs.html", {
        "liked_songs": liked_songs,
    })


# ==============================
# 둘러보기 페이지
# ==============================
def browse(request):
    # 장르별, 아티스트별 등 다양한 카테고리
    all_songs = Song.objects.all().order_by('-view_count')[:20]
    artists = Artist.objects.all()[:12]
    albums = Album.objects.all()[:12]
    
    return render(request, "player/browse.html", {
        "all_songs": all_songs,
        "artists": artists,
        "albums": albums,
    })


# ==============================
# 보관함 페이지
# ==============================
def library(request):
    # 최근 재생 기록
    recent_plays = PlayHistory.objects.filter(user_id=1).order_by('-played_at')[:20]
    
    # 좋아요한 곡 수
    liked_count = Likes.objects.filter(user_id=1).count()
    
    return render(request, "player/library.html", {
        "recent_plays": recent_plays,
        "liked_count": liked_count,
    })


# ==============================
# 검색 기능
# ==============================
def search(request):
    query = request.GET.get('q', '')
    results = []
    
    if query:
        # 노래 제목, 아티스트 이름, 앨범 제목으로 검색
        results = Song.objects.filter(
            Q(title__icontains=query) |
            Q(artist__name__icontains=query) |
            Q(album__title__icontains=query)
        ).distinct()[:50]
    
    return render(request, "player/search.html", {
        "query": query,
        "results": results,
    })
