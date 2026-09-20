from django.contrib import admin
from dashboard.models import Teacher



from .models import dashCourse

# Customize how Course appears in the admin panel
class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_title', 'tutor_name', 'course_date' )
    search_fields = ('course_title', 'tutor_name')
    list_filter = ('course_date',)
    ordering = ('-course_date',)

# Register the Course model
admin.site.register(dashCourse, CourseAdmin)




class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'profession', 'created_at')
    search_fields = ('name', 'profession')
    list_filter = ('profession',)
    ordering = ('name',)

admin.site.register(Teacher, TeacherAdmin)


from django.contrib import admin
from dashboard.models import Activity

# Register the Activity model with the admin interface

class ActivityAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')  # Display the activity ID and name in the admin list
    search_fields = ('name',)      # Add a search bar to search activities by name

admin.site.register(Activity, ActivityAdmin)


from dashboard.models import StatBox

# Create a ModelAdmin class to customize the admin interface for StatBox
class StatBoxAdmin(admin.ModelAdmin):
    list_display = ('number', 'label')  # Display these fields in the list view
    search_fields = ('label',)           # Add a search box for the label field

# Register the StatBox model with the custom admin interface
admin.site.register(StatBox, StatBoxAdmin)


from dashboard.models import StatBox1

# Create a ModelAdmin class to customize the admin interface for StatBox
class StatBoxAdmin1(admin.ModelAdmin):
    list_display = ('number', 'label')  # Display these fields in the list view
    search_fields = ('label',)           # Add a search box for the label field

# Register the StatBox model with the custom admin interface
admin.site.register(StatBox1, StatBoxAdmin1)


from dashboard.models import StatBox2

# Create a ModelAdmin class to customize the admin interface for StatBox
class StatBoxAdmin2(admin.ModelAdmin):
    list_display = ('number', 'label')  # Display these fields in the list view
    search_fields = ('label',)           # Add a search box for the label field

# Register the StatBox model with the custom admin interface
admin.site.register(StatBox2, StatBoxAdmin2)

from dashboard.models import StatBox3

# Create a ModelAdmin class to customize the admin interface for StatBox
class StatBoxAdmin3(admin.ModelAdmin):
    list_display = ('number', 'label')  # Display these fields in the list view
    search_fields = ('label',)           # Add a search box for the label field

# Register the StatBox model with the custom admin interface
admin.site.register(StatBox3, StatBoxAdmin3)



from dashboard.models import ProfileReport

# Create a ModelAdmin class to customize the admin interface for ProfileReport
class ProfileReportAdmin(admin.ModelAdmin):
    list_display = ('year', 'percentage', 'report_value')  # Display these fields in the list view
    search_fields = ('year',)                               # Add a search box for the year field

# Register the ProfileReport model with the custom admin interface
admin.site.register(ProfileReport, ProfileReportAdmin)



from django.contrib import admin
from dashboard.models import Assignment
from datetime import date


class AssignmentAdmin(admin.ModelAdmin):
    # Fields to display in the admin list view
    list_display = ('title', 'status', 'deadline', 'progress', 'is_late')
    
    # Filters to simplify search in the admin
    list_filter = ('status', 'deadline')
    
    # Searchable fields in the admin
    search_fields = ('title',)
    
    # Default ordering of the records
    ordering = ('status', 'deadline')
    
    # Field organization for adding/editing an assignment
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'status', 'deadline'),
        }),
        ('Progress', {
            'fields': ('progress',),
            'description': 'Set the progress for ongoing assignments in percentage.',
        }),
    )
    
    # Read-only fields
    readonly_fields = ('is_late',)

    # Custom method to calculate overdue assignments
    def is_late(self, obj):
        """Check if the assignment is overdue."""
        if obj.deadline < date.today() and obj.status == 'ongoing':
            return True
        return False
    is_late.boolean = True  # Show as a boolean icon

    # Bulk actions
    actions = ['mark_as_completed', 'reset_progress']

    def mark_as_completed(self, request, queryset):
        """Mark selected assignments as completed."""
        queryset.update(status='completed', progress=100)
        self.message_user(request, "Selected assignments marked as completed.")
    mark_as_completed.short_description = 'Mark as completed'

    def reset_progress(self, request, queryset):
        """Reset progress for selected assignments."""
        queryset.update(progress=0)
        self.message_user(request, "Progress reset for selected assignments.")
    reset_progress.short_description = 'Reset progress'

admin.site.register(Assignment, AssignmentAdmin)


# admin.py
from django.contrib import admin
from dashboard.models import Event


class EventAdmin(admin.ModelAdmin):
    # Fields to display in the admin list view
    list_display = ('title', 'date', 'time', 'location', 'short_description')
    
    # Fields to allow searching
    search_fields = ('title', 'description', 'location')
    
    # Filters to refine the displayed events
    list_filter = ('date', 'location')
    
    # Editable fields directly in the list view
    list_editable = ('date', 'time', 'location')
    
    # Pagination settings
    list_per_page = 10
    
    # Date hierarchy for quick navigation by date
    date_hierarchy = 'date'
    
    # Detailed view configuration
    fieldsets = (
        ("Event Information", {
            'fields': ('title', 'description')
        }),
        ("Schedule Details", {
            'fields': ('date', 'time', 'location')
        }),
    )
    
    # Prepopulated fields (if applicable, for example, slugs)
    # prepopulated_fields = {"slug": ("title",)}
    
    def short_description(self, obj):
        """Custom method to show a short version of the description."""
        return obj.description[:50] + "..." if len(obj.description) > 50 else obj.description
    short_description.short_description = 'Description'
admin.site.register(Event, EventAdmin)


from .models import Achievement


class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon',)
    search_fields = ('title',)
admin.site.register(Achievement, AchievementAdmin)


from dashboard.models import Activities


class ActivitiesAdmin(admin.ModelAdmin):
    list_display = ('title', 'trainer_name', 'description', 'image')
    search_fields = ('title', 'trainer_name', 'description')

admin.site.register(Activities, ActivitiesAdmin)



from dashboard.models import Workshop


class WorkshopAdmin(admin.ModelAdmin):
    list_display = ('title', 'trainer_name', 'description', 'image', 'date')
    search_fields = ('title', 'trainer_name', 'description')
admin.site.register(Workshop, WorkshopAdmin)


# admin.py
from django.contrib import admin
from .models import StudentActivity

# Register the StudentActivity model in the admin interface
class StudentActivityAdmin(admin.ModelAdmin):
    # Display these fields in the list view
    list_display = ('date', 'title', 'description')

    # Enable search functionality for the title and description fields
    search_fields = ('title', 'description')

    # Add filtering options in the admin interface (optional)
    list_filter = ('date',)

    # Customize the admin form to display fields in a particular order
    fields = ('date', 'title', 'description')

    # Make the date field editable inline if needed (optional)
    date_hierarchy = 'date'

admin.site.register(StudentActivity, StudentActivityAdmin)







# Register your models here.
