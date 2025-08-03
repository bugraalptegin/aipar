# aipar/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Agar avval agents va meetings-ga ham "api/" prefix qo‘ymagan bo‘lsangiz, shunday qilib o‘zgartiring:
    path('api/agents/', include('agents.urls')),
    path('api/chat/',   include('chat.urls')),      # ← endi /api/chat/ ga mos keladi
    path('api/meetings/', include('meetings.urls')),

    # Agar siz frontend dashboard uchun meetings sahifasini ham rootga ulamoqchi bo‘lsangiz:
    path('', include('meetings.urls')),             # /meetings/ diqqat, meetings/urls.py ichida routing bor
]
