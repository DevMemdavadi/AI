from django.urls import path

from .views import (
    RegisterAPIView,
    LoginAPIView,
    UserProfileAPIView,
    CategoryListAPIView,
    ContactusCreateAPIView,
    ComplaintCreateAPIView,
    UserComplaintListAPIView,
)

urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('profile/<int:pk>/', UserProfileAPIView.as_view(), name='profile'),
    path('categories/', CategoryListAPIView.as_view(), name='categories'),
    path('contact/', ContactusCreateAPIView.as_view(), name='contact'),
    path('complaints/', ComplaintCreateAPIView.as_view(), name='complaints'),
    path('complaints/user/<int:user_id>/', UserComplaintListAPIView.as_view(), name='user-complaints'),
]
