from django.contrib import admin
from .models import Movie

# Movie model ko admin panel mein register kar rahe hain
admin.site.register(Movie)