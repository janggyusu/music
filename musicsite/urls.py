from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static   # ★ 이거 추가해야 함!

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('player.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
