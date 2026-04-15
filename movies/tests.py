from django.test import TestCase

# Create your tests here.
import google.generativeai as genai

genai.configure(api_key="AIzaSyDxz8CPAxlPJRhC3zEmkEmtOYLK2sV6Frw")

print("الموديلات المتاحة ليك اللي بتدعم الشات:")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)