from dataclasses import fields
from rest_framework import serializers
from .models import Watchlist

class WatchlistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Watchlist
        fields = ['id','title', 'imdb_id', 'poster', 'year', 'added_at']