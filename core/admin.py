from django.contrib import admin

from .models import (
    Contact,
    GalleryItem,
    News,
    Resource,
    Scholarship,
    SiteStats,
    Subscriber,
    TeamMember,
    Video,
)


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'tag', 'date', 'featured')
    list_filter = ('tag', 'featured')
    search_fields = ('title', 'excerpt', 'body')


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'duration', 'views', 'featured')
    list_filter = ('category', 'featured')
    search_fields = ('title', 'description')


@admin.register(Scholarship)
class ScholarshipAdmin(admin.ModelAdmin):
    list_display = ('title', 'provider', 'country', 'level', 'status', 'deadline')
    list_filter = ('status', 'level', 'country')
    search_fields = ('title', 'provider', 'description')


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'count')
    list_filter = ('category',)
    search_fields = ('title', 'desc')


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ('label', 'caption', 'span')
    search_fields = ('label', 'caption')


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'email')
    search_fields = ('name', 'role')


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_read', 'submitted_at')
    list_filter = ('is_read',)
    search_fields = ('name', 'email', 'subject', 'message')


@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'created_at')
    search_fields = ('email',)


@admin.register(SiteStats)
class SiteStatsAdmin(admin.ModelAdmin):
    list_display = ('subscribers', 'videos', 'provinces', 'schools', 'scholarships')
