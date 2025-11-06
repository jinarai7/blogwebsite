from django.urls import path
from blog import views as blog_views
from . import views
from .views import *
urlpatterns = [
    path("",blog_views.signup,name='signup'),
    path("login",blog_views.login,name='login'),
    path("logout",blog_views.logout_view,name='logout'),
    path('home',blog_views.home,name="home"),
    path('create/', blog_views.create_post, name='create_post'),
    path('edit/<int:post_id>/', blog_views.edit_post, name='edit_post'),
    path('delete/<int:post_id>/', blog_views.delete_post, name='delete_post'),
    path('like/<int:post_id>/', blog_views.like_post, name='like_post'),
    path('share/<int:post_id>/', blog_views.share_post, name='share_post'),
    path('profile/', views.profile_view, name='profile'),  # <--- name='profile' is required
    path('profile/edit/', views.edit_profile, name='edit_profile'),
]