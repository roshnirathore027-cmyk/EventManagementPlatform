
from django.contrib import admin
from .models import Organization, Event


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('organization_name', 'email', 'phone')
    search_fields = ('organization_name', 'email')


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'organization', 'date', 'time', 'venue')
    search_fields = ('title', 'venue')
    list_filter = ('date', 'organization')
