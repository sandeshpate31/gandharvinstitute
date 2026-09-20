from django.db import models



# from django.db import models

# class Admission(models.Model):
#     first_name = models.CharField(max_length=100)
#     last_name = models.CharField(max_length=100)
#     age = models.PositiveIntegerField()
#     dob = models.DateField()
#     gender = models.CharField(max_length=10)
#     father_name = models.CharField(max_length=100)
#     father_occupation = models.CharField(max_length=100)
#     father_contact = models.CharField(max_length=15)
#     permanent_address = models.TextField()
#     temporary_address = models.TextField()
#     city = models.CharField(max_length=100)
#     state = models.CharField(max_length=100)
#     country = models.CharField(max_length=100)
#     pincode = models.CharField(max_length=10)
#     previous_school = models.CharField(max_length=100)
#     qualification = models.CharField(max_length=100)
#     degree_name = models.CharField(max_length=100)
#     drama_training = models.TextField()
#     theatre_experience = models.TextField()
#     performance_experience = models.TextField()
#     special_skills = models.TextField()
#     acting_group = models.TextField()
#     desired_course = models.CharField(max_length=100)
#     experience_level = models.CharField(max_length=20)
#     photo_upload = models.ImageField(upload_to='photos/')
#     signature_upload = models.ImageField(upload_to='signatures/')

#     def __str__(self):
#         return f"{self.first_name} {self.last_name}"




from django.db import models

class Admission(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]
    COURSE_CHOICES = [
        ('acting', 'Acting'),
        ('dancing', 'Dancing'),
        ('costume', 'Costume Design'),
        ('set', 'Set Design'),
        ('property', 'Property Management'),
        ('singing', 'Singing'),
    ]
    EXPERIENCE_LEVEL_CHOICES = [
        ('basic', 'Basic'),
        ('advanced', 'Advanced'),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    age = models.PositiveIntegerField()
    phone_no = models.CharField(max_length=15)
    gmail=models.CharField(max_length=15)
    dob = models.DateField(max_length=20)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    father_name = models.CharField(max_length=100)
    father_occupation = models.CharField(max_length=100)
    father_contact = models.CharField(max_length=15)
    
    permanent_address = models.TextField()
    temporary_address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    pincode = models.CharField(max_length=6)
    
    previous_school = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    degree_name = models.CharField(max_length=100)
    
    drama_training = models.TextField()
    theatre_experience = models.TextField()
    performance_experience = models.TextField()
    special_skills = models.CharField(max_length=100)
    acting_group = models.CharField(max_length=100)
    
    desired_course = models.CharField(max_length=20, choices=COURSE_CHOICES)
    experience_level = models.CharField(max_length=10, choices=EXPERIENCE_LEVEL_CHOICES)
    
    photo_upload = models.ImageField(upload_to='photos/')
    signature_upload = models.ImageField(upload_to='signatures/')
    
    def _str_(self):
        return f"{self.first_name} {self.last_name} - {self.desired_course}"
# # Create your models here.
