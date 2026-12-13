from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing_page'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('members/', views.members, name='members'),
    path('chores/', views.chores, name='chores'),
    path('add_chore/', views.add_chore, name='add_chore'),
    path('edit_chore/<int:chore_id>/', views.edit_chore,
         name='edit_chore'),
    path('delete_chore/<int:chore_id>/', views.delete_chore,
         name='delete_chore'),
    path('add_member/', views.add_member, name='add_member'),
    path('edit_member/<int:member_id>/', views.edit_member,
         name='edit_member'),
    path('delete_member/<int:member_id>/', views.delete_member,
         name='delete_member'),
    path('schedule/', views.schedule, name='schedule'),
    path('completed_chore/<int:chore_id>', views.complete_chore,
         name='complete_chore'),
    path('profile/', views.profile, name='profile'),
    path('test404/', views.custom_404, {'exception': None},
         name='test404'),
    path('test403/', views.custom_403, name='test403'),
]
