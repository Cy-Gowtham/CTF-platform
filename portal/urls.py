from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from arena import views
urlpatterns = [
    path('admin/',admin.site.urls),
    path('',views.home),
    path('challenge/<int:pk>/',views.home),
    path('download/<int:pk>/',views.download),
    path('scoreboard/',views.board),
    path('register/',views.register),
    path('login/',LoginView.as_view(template_name='auth.html')),
    path('logout/',LogoutView.as_view()),
]
