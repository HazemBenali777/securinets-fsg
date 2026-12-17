from django.shortcuts import render
from .models import TeamMember, Event, Announcement


def home(request):
    team_members = TeamMember.objects.filter(is_active=True)

    events = Event.objects.filter(
        is_published=True
    ).order_by('event_date')

    announcements = Announcement.objects.filter(
        is_published=True
    ).order_by('-created_at')

    return render(request, 'core/home.html', {
        'team_members': team_members,
        'events': events,
        'announcements': announcements,
    })