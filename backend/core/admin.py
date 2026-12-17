from django.contrib import admin
from .models import TeamMember
from .models import TeamMember, Event, Announcement

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'role', 'display_order', 'is_active')
    list_filter = ('is_active', 'role')
    search_fields = ('full_name', 'role')
    list_editable = ('display_order', 'is_active')
    ordering = ('display_order', 'full_name')
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'event_date',
        'location',
        'status',
        'is_published',
    )

    list_filter = (
        'status',
        'is_published',
        'event_date',
    )

    search_fields = (
        'title',
        'description',
        'location',
    )

    list_editable = (
        'status',
        'is_published',
    )

    ordering = ('event_date',)
@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'is_published')
    list_filter = ('is_published', 'created_at')
    search_fields = ('title', 'content')
    list_editable = ('is_published',)
    ordering = ('-created_at',)
