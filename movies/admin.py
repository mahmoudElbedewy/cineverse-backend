from django.contrib import admin
from .models import Watchlist

class WatchlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'year', 'added_at')
    
    search_fields = ('title', 'imdb_id', 'user__email')
    
    list_filter = ('year', 'added_at')
    
    list_per_page = 50

admin.site.register(Watchlist, WatchlistAdmin)