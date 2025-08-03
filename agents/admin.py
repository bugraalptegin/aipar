from django.contrib import admin
from .models import Agent, Faction, Ideology, ModelID

class FactionAdmin(admin.ModelAdmin):
    filter_horizontal = ('ideologies',)

admin.site.register(Faction, FactionAdmin)
admin.site.register(Agent)
admin.site.register(Ideology)
admin.site.register(ModelID)
