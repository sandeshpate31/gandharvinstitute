# from django.contrib import admin
# from update.models import YourProfileModel  # Replace with your actual model name

# class ProfileAdmin(admin.ModelAdmin):
#     list_display = ('name', 'email', 'phone_no', 'address')  # Fields to display in the list view
#     search_fields = ('name', 'email')  # Fields to enable search
#     list_filter = ('email',)  # Add filters on the right sidebar

# admin.site.register(YourProfileModel, ProfileAdmin)

from django.contrib import admin
from update.models import Profile

class ProfileAdmin(admin.ModelAdmin):
    list_display = ('Name', 'email', 'phone_no', 'address')
    search_fields = ('Name', 'email')
    ordering = ('Name',)

admin.site.register(Profile, ProfileAdmin)

