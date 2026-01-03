from django.urls import path


from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('quiz/', views.quiz, name='quiz'),
    path('api/get-quiz/', views.get_quiz, name='get-quiz'),
]