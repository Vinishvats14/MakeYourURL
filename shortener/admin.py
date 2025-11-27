from django.contrib import admin
from .models import Link, Click

@admin.register(Link)
class LinkAdmin(admin.ModelAdmin):
    list_display = ('short_code', 'original_url', 'created_at', 'owner')
    readonly_fields = ('short_code', 'created_at')

@admin.register(Click)
class ClickAdmin(admin.ModelAdmin):
    list_display = ('link', 'timestamp', 'ip_address')
    readonly_fields = ('timestamp',)

