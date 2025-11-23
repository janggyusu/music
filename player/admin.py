from django.contrib import admin
from .models import Artist, Album, Song, User, Playlist, PlaylistSong, Likes, PlayHistory

admin.site.register(Artist)
admin.site.register(Album)
admin.site.register(Song)
admin.site.register(User)
admin.site.register(Playlist)
admin.site.register(PlaylistSong)
admin.site.register(Likes)
admin.site.register(PlayHistory)
