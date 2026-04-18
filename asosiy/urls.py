from django.urls import path

from .views import *

urlpatterns = [
    path("", home, name="home"),
    path("movie_inside/<int:movie_id>/", movi_inside, name="movie_inside"),
    path("aloqa/", aloqa, name="aloqa"),
    path('login/', login, name='login'),
    path('qoida/', qoida, name='qoida'),
    path('premyera/', premyera, name='premyera'),
    path("movie_inside_2/<int:movie_id>/", movi_inside_2, name="movie_inside_2"),
]
