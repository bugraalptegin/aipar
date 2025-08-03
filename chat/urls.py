from django.urls import path
from .views import ChatView

urlpatterns = [
    # API endpoint
    path('', ChatView.as_view(), name='chat'),
]
