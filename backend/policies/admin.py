from django.contrib import admin
from .models import Policy, Review, Bookmark, Job

# Register your models here.
admin.site.register(Policy)
admin.site.register(Review)
admin.site.register(Bookmark)
admin.site.register(Job)
