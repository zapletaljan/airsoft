from django.contrib import admin
from .models import Arena, Hrac, Akce  #

# Registrace modelů, aby se objevily v adminu
admin.site.register(Arena)
admin.site.register(Hrac)
admin.site.register(Akce)