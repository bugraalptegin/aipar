from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AgentViewSet, FactionViewSet, IdeologyViewSet, ModelIDViewSet

router = DefaultRouter()
router.register(r'agents', AgentViewSet)
router.register(r'factions', FactionViewSet)
router.register(r'ideologies', IdeologyViewSet)
router.register(r'models', ModelIDViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
