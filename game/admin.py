from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Category, Word, Score

admin.site.register(Category)
admin.site.register(Word)
admin.site.register(Score)
