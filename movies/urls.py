from django.urls import include, path

from .views import search_movie,WatchlistViewSet ,movie_details, gemini_chat
from rest_framework.routers import DefaultRouter


router =DefaultRouter()
router.register(r'Watchlist' , WatchlistViewSet , basename='watchlist')

urlpatterns = [
    path('search/' , search_movie),
    path('details/' , movie_details),
    path('chat/', gemini_chat),
    path('' , include(router.urls)),
]
