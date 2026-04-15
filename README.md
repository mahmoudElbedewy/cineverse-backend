# 🎬 CineVerse - Backend (API)

This is the backend service for **CineVerse**, an AI-Powered Movie Explorer application. It is built using **Django** and **Django REST Framework (DRF)**, providing secure APIs for user authentication, movie searching, and an interactive AI chat assistant.

👉 **[Click here to see the Frontend Repository](https://github.com/mahmoudElbedewy/CineVerse-Frontend)**

## ✨ Features
- **Authentication:** Secure JWT-based authentication (Login, Register, Token Refresh, Blacklist).
- **Movie API:** Integration with OMDB API to fetch movie details and search results.
- **AI Assistant:** Integration with Google's **Gemini 2.5 Flash** to provide smart movie recommendations.
- **Watchlist Management:** CRUD operations for users to save and manage their favorite movies.
- **API Documentation:** Interactive Swagger UI documentation.

## 🛠️ Tech Stack
- **Framework:** Python 3, Django, Django REST Framework
- **Security:** SimpleJWT
- **Database:** SQLite (Development) / Ready for PostgreSQL
- **AI Integration:** Google Generative AI SDK

## 🚀 Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/mahmoudElbedewy/CineVerse-Backend.git](https://github.com/mahmoudElbedewy/CineVerse-Backend.git)
   cd CineVerse-Backend