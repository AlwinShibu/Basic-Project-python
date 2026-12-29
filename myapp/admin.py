from django.contrib import admin
# myapp/admin.py
from .models import Post
# Register your models here.
admin.site.register(Post)
