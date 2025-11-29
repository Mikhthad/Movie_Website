from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.register_view,name='register'),
    path('login/',views.login_view,name='login'),
    path('home/',views.home_view,name='home'),
    path('logout/', views.logout_view, name='logout'),
    path('edit_profile/',views.edit_profile,name='edit_profile'),
    path('add_movie/',views.add_movie,name='add_movie'),
    path('delete_movie/<int:id>/',views.delete_movie,name='delete_movie'),
    path('movie_update/<int:id>/',views.update_movie,name='movie_update')
]