from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Participant


class ParticipantResource(resources.ModelResource):
    """Resource class for importing/exporting Participant data."""

    class Meta:
        model = Participant
        fields = ('id', 'name', 'email', 'phone_number', 'address', 'business_name',
                  'can_contribute', 'created_at', 'updated_at')
        export_order = fields


@admin.register(Participant)
class ParticipantAdmin(ImportExportModelAdmin):
    """Enhanced admin interface for Participant model with import/export capabilities."""

    resource_class = ParticipantResource

    list_display = ['name', 'email', 'business_name', 'phone_number', 'can_contribute', 'created_at']
    list_filter = ['can_contribute', 'created_at', 'updated_at']
    search_fields = ['name', 'business_name', 'phone_number', 'email', 'address']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']

    # Fieldsets for better organization in the detail view
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'phone_number', 'address')
        }),
        ('Business Information', {
            'fields': ('business_name', 'can_contribute')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    # Add date hierarchy for easy navigation
    date_hierarchy = 'created_at'

    # Actions
    actions = ['mark_as_contributor', 'mark_as_non_contributor']

    def mark_as_contributor(self, request, queryset):
        """Mark selected participants as contributors."""
        updated = queryset.update(can_contribute=True)
        self.message_user(request, f'{updated} participant(s) marked as contributor(s).')
    mark_as_contributor.short_description = 'Mark as contributor'

    def mark_as_non_contributor(self, request, queryset):
        """Mark selected participants as non-contributors."""
        updated = queryset.update(can_contribute=False)
        self.message_user(request, f'{updated} participant(s) marked as non-contributor(s).')
    mark_as_non_contributor.short_description = 'Mark as non-contributor'
