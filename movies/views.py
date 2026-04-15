from rest_framework.response import Response
from rest_framework.decorators import api_view , action
import requests
from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets
from .serializers import WatchlistSerializer
from .models import Watchlist
from django.http import JsonResponse
from google import genai
from google.genai import types
import os

# Create your views here.


@api_view(["GET"])
def search_movie(request):
    query = request.query_params.get("s", "")
    page = request.query_params.get("page", 1)
    api_key = os.getenv('OMDB_API_KEY')
    url = f"https://www.omdbapi.com/?apikey={api_key}&s={query}&page={page}"
    response = requests.get(url)
    data = response.json()
    return Response(data)

@api_view(["GET"])
def movie_details(request):
    query = request.query_params.get("i", "")
    api_key = "f7040840"
    url = f"https://www.omdbapi.com/?apikey={api_key}&i={query}"
    response = requests.get(url)
    data = response.json()
    return Response(data)

class WatchlistViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = WatchlistSerializer

    def get_queryset(self):
        return Watchlist.objects.filter(user=self.request.user).order_by("-added_at")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False , methods=['post'])
    def toggle(self , request):
        movie_id = request.data.get('imdb_id')
        movie_exist = Watchlist.objects.filter(user = self.request.user , imdb_id=movie_id)
        if movie_exist:
            movie_exist.delete()
            return Response({'message': 'film deleted', 'action': 'removed'})
        
        else:
            serializer = WatchlistSerializer(data = request.data)
            if serializer.is_valid():
                serializer.save(user = request.user)
                return Response({'message': 'film added', 'action': 'added', 'data': serializer.data})
            return Response(serializer.errors, status=400)


# Don't forget to put your actual API key here

@api_view(['POST'])
def gemini_chat(request):
    user_message = request.data.get("message", "")
    chat_history = request.data.get("history", [])
    
    system_instruction = """You are an AI assistant inside a movie website.
    Your job is to chat naturally with the user about movies, preferences, and interests.

    Rules:
    - Keep the conversation friendly and short.
    - Ask the user about their favorite genres, actors, or mood.
    - After a few messages (3–6 messages), suggest a list of movies (NOT just one movie, give 3–5 movies).
    - Format suggestions clearly like:
      SUGGESTIONS:
      - Movie 1
      - Movie 2
      - Movie 3
    - After suggesting, ask the user: "Do you want me to search for these movies?"
    - If the user agrees, respond ONLY with:
      ACTION: SEARCH
      MOVIES: movie1, movie2, movie3
    - If the user refuses, continue chatting normally.
    - Never break character.
    - Never return code.
    - Always follow the format strictly when suggesting or triggering search.
    CRITICAL RULES:
    1. NEVER complain about space limitations, character limits, or say you cannot provide a certain number of movies.
    2. If the user asks for 10, 20, or even 50 movies, YOU MUST generate the full list immediately without asking to split it.
    3. DO NOT apologize or make excuses. Execute the command directly.
    4. When formatting the output, ALWAYS strictly follow the ACTION: SEARCH and MOVIES: format.
    """
    
    
    try:
        client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))
        
        formatted_contents = []
        for msg in chat_history:
            formatted_contents.append(
                types.Content(
                    role=msg["role"], 
                    parts=[types.Part.from_text(text=msg["text"])]
                )
            )

        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=formatted_contents, 
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
            )
        )
        
        return JsonResponse({"reply": response.text})
        
    except Exception as e:
        print("====== GEMINI ERROR ======")
        print(str(e)) 
        print("==========================")
        if "429" in error_str or "quota" in error_str or "exhausted" in error_str:
            friendly_message = "لقد تجاوزت الحد المسموح للأسئلة. يرجى الانتظار دقيقة والمحاولة مجدداً. ⏳"
            status_code = 429
            
        elif "403" in error_str or "permission" in error_str or "api key" in error_str:
            friendly_message = "مشكلة في التصريح أو انتهت الباقة. يرجى المحاولة لاحقاً. 🚫"
            status_code = 403
            
        elif "503" in error_str or "overloaded" in error_str:
            friendly_message = "سيرفرات الذكاء الاصطناعي عليها ضغط حالياً. جرب كمان شوية. 🛠️"
            status_code = 503
            
        else:
            friendly_message = "حدث خطأ غير متوقع، يرجى المحاولة مرة أخرى."
            status_code = 500

        return JsonResponse({"error": friendly_message}, status=status_code)
        
def custom_404(request, exception):
    return JsonResponse({
        "error": "Not Found",
        "message": "The endpoint you are looking for does not exist."
    }, status=404)