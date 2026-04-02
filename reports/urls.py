from django.urls import path
from . import views

urlpatterns = [
    path('',                views.home,         name='home'),
    path('report/',         views.report_issue, name='report_issue'),
    path('track/',          views.track_issues, name='track_issues'),
    path('track/<int:pk>/', views.track_issue,  name='track_issue'),
    path('signup/',         views.signup_view,  name='signup'),
    path('login/',          views.login_view,   name='login'),
    path('logout/',         views.logout_view,  name='logout'),
    path('about/',          views.about,        name='about'),
    path('contact/',        views.contact,      name='contact'),
    path('dashboard/',      views.dashboard,    name='dashboard'),  # ← add this
]