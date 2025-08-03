from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MeetingViewSet, parliament_view, session_detail

router = DefaultRouter()
router.register(r'meetings', MeetingViewSet, basename='meeting')

urlpatterns = [
    path('api/', include(router.urls)),
    path('', parliament_view, name='parliament-dashboard'),
    path('<int:pk>/', session_detail, name='session-detail'),
]
