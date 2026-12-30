from django.contrib import admin
from .models import Challenge, Progress
admin.site.register(Challenge)
@admin.register(Progress)
class ProgressAdmin(admin.ModelAdmin):
    list_display = ('user','challenge','opened','attempts','score','solved')
