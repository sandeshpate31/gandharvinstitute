from django.db import models





class dashCourse(models.Model):
    tutor_name = models.CharField(max_length=100,default=True)
    tutor_image = models.ImageField(upload_to='tutors/')
    course_title = models.CharField(max_length=200)
    course_date = models.DateField()
    thumbnail = models.ImageField(upload_to='thumbnails/')
    # video_count = models.IntegerField(default=False,blank=False)
    registration_link = models.URLField()

    def __str__(self):
        return self.course_title




class Teacher(models.Model):
    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='images/')
    youtube = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    facebook = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)  # Add this line

    def __str__(self):
        return self.name



class Activity(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

from django.db import models

class StatBox(models.Model):
    number = models.CharField(max_length=100)  # This will be the number in the h4 tag
    label = models.CharField(max_length=100)   # This will be the text in the span tag

    def __str__(self):
        return self.label
    
class StatBox1(models.Model):
    number = models.CharField(max_length=100)  # This will be the number in the h4 tag
    label = models.CharField(max_length=100)   # This will be the text in the span tag

    def __str__(self):
        return self.label
    
class StatBox2(models.Model):
    number = models.CharField(max_length=100)  # This will be the number in the h4 tag
    label = models.CharField(max_length=100)   # This will be the text in the span tag

    def __str__(self):
        return self.label
class StatBox3(models.Model):
    number = models.CharField(max_length=100)  # This will be the number in the h4 tag
    label = models.CharField(max_length=100)   # This will be the text in the span tag

    def __str__(self):
        return self.label
    
from django.db import models

class ProfileReport(models.Model):
    year = models.CharField(max_length=4)         # This will hold the year (e.g., "2021")
    percentage = models.CharField(max_length=10)   # This will hold the percentage value (e.g., "^68.2%")
    report_value = models.CharField(max_length=20) # This will hold the value for h3 (e.g., "$84,686k")

    def __str__(self):
        return f"Report for {self.year}"





# models.py
from django.db import models

class Assignment(models.Model):
    STATUS_CHOICES = [
        ('ongoing', 'Ongoing'),
        ('upcoming', 'Upcoming'),
        ('completed', 'Completed'),
    ]

    title = models.CharField(max_length=255)
    deadline = models.DateField()
    progress = models.IntegerField(default=0)  # For ongoing assignments
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='upcoming')

    def __str__(self):
        return self.title



class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    time = models.CharField(max_length=100)  # Example: "4:00 PM - 6:00 PM"
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.title
    



class Achievement(models.Model):
    icon = models.CharField(max_length=100)  # For the emoji icon
    title = models.CharField(max_length=255)  # Title of the achievement (e.g., "Gold Medal in Sports")
    # description = models.TextField(default=True,null=False)  # Additional description about the achievement

    def __str__(self):
        return self.title
    


class Activities(models.Model):
    title = models.CharField(max_length=255)  # Activity name (e.g., "Singing", "Acting")
    description = models.TextField()  # Description about the activity
    trainer_name = models.CharField(max_length=255)  # Trainer's name
    image = models.ImageField(upload_to='activities_images/')  # Image for the activity

    def __str__(self):
        return self.title
    


class Workshop(models.Model):
    title = models.CharField(max_length=255)  # Title of the workshop (e.g., "Singing Workshop")
    description = models.TextField()  # Description about the workshop
    trainer_name = models.CharField(max_length=255)  # Trainer's name
    image = models.ImageField(upload_to='workshops_images/')  # Image for the workshop
    date = models.DateField()  # Optional: Date of the workshop (you can add this if needed)

    def __str__(self):
        return self.title
    


class StudentActivity(models.Model):
    date = models.DateField()  # Date of the activity
    title = models.CharField(max_length=255)  # Title of the activity (e.g., "Course Enrollment")
    description = models.TextField()  # Description of the activity (e.g., "Enrolled in Advanced Acting Course")

    def __str__(self):
        return f"{self.title} on {self.date}"
    














# Create your models here.
