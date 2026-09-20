from django.contrib import admin



# # admin.py
# from django.contrib import admin
# from drama.models import Admission

# class AdmissionFormAdmin(admin.ModelAdmin):
#     list_display = ('first_name', 'last_name', 'age', 'dob', 'gender')
#     search_fields = ('first_name', 'last_name', 'father_name')

# admin.site.register(Admission, AdmissionFormAdmin)



from django.contrib import admin
from drama.models import Admission

class AdmissionAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'desired_course', 'experience_level', 'city','phone_no','gmail',]
    search_fields = ['first_name', 'last_name', 'desired_course']
    list_filter = ['desired_course', 'experience_level']

admin.site.register(Admission,AdmissionAdmin)

# Register your models here.
