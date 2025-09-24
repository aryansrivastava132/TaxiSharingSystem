from django.urls import path
from . import views
urlpatterns=[
    path('', views.home, name="home"),
    path('register/', views.register, name="register"),
    path('login/', views.login, name="login"),
    path('logout/', views.logout_view, name="logout"),
    path('about/', views.about, name="about"),
    path('contact/', views.contact, name="contact"),
    path('dashboard/', views.dashboard, name="dashboard"),
    path('search_ride/', views.search_ride, name='search_ride'),
    path('user_dashboard/', views.user_dashboard, name='user_dashboard'),
    path('ride/', views.ride_results, name='ride_results'),
    path('terms/', views.terms, name="terms"),
    path('privacy/', views.privacy, name="privacy"),
    path('hr/', views.hr, name="hr"),
    path('adm/',views.adm,name="adm"),
    path('maintainance/',views.maintain,name="maintain"),
path('route/',views.route,name="route"),
path('finance/',views.finance,name="finance"),
path('quality/',views.quality,name="quality"),
path('movement/', views.movement, name="movement"),

]