from django.http import HttpResponse
# from django.shortcuts import render, redirect
from django.contrib import messages
# from admission.models import Admission

from django.shortcuts import render,redirect
from django.contrib.auth import authenticate
from django.contrib.auth import login,logout
from django.contrib import messages
from django.contrib.auth.models import User

from myservice.models import ClassCard #this is home page of an service card section
from myservice.models import Play #this is an homepage slider

from myservice.models import Placement



from aboutus.models import SlidersImage  #this is an about slider
from aboutus.models import SliderssOne, SliderssTwo  #this is an about automatic slider
from aboutus.models import TeamMembers   #this is an team member 
from aboutus.models import AddCourseabout #add dropdwon for about
from myservice.models import Photo, Feature #this is an home page of an about sectionn #this is an home page of an about section
from coursepage.models import CourseContent #this is an course section
from coursepage.models import FeatureCard #this is an course feature section
from coursepage.models import Workshopnew #this is an workshop course section
# from myservice.models import Servicecard #this is an course service section
from myservice.models import AddCourse #add dropdwon for homepage
from coursepage.models import AddDropdownCourses  #add dropdwon for course
from coursepage.models import Servicecard #this is an course service section
from play.models import SliderImage
from dance.models import DanceSection
from dance.models import DanceFeature
from dance.models import Course,  Duration, Fee,CourseSyllabus
from dance.models import  CardSliderItem
from acting.models import ActingSection
from acting.models import  ActingFeature
from acting.models import Acting, ActDuration, ActingFee
from acting.models import  ActingSyllabus
from acting.models import ActingCardSliderItem
from set.models import setSection
from set.models import  setFeature
from set.models import setcourse, setDuration,setFee
from set.models import   setCourseSyllabus
from set.models import setCardSliderItem


from singing.models import singingSection
from singing.models import  singingFeature
from singing.models import singingcourse, singingDuration,singingFee
from singing.models import singingCourseSyllabus
from singing.models import singingCardSliderItem
from flimmaking.models import flimSection
from flimmaking.models import  flimFeature
from flimmaking.models import flimcourse, flimDuration,flimFee
from flimmaking.models import flimCourseSyllabus
from flimmaking.models import flimCardSliderItem


from designing.models import costumeSection
from designing.models import  costumeFeature
from designing.models  import costumecourse, costumeDuration,costumeFee
from designing.models import  costumeCourseSyllabus
from designing.models  import costumeCardSliderItem

from dashboard.models import dashCourse



   



    











def homepage(request):
    cards = ClassCard.objects.all()
    plays = Play.objects.all()
    photos = Photo.objects.all()
    features = Feature.objects.all()
    dropdown = AddCourse.objects.all()
    placements = Placement.objects.all()
    
    
    # Pass dropdown data to the template
    
    context = {
        'cards': cards,
        'plays': plays,
        'photos': photos, 
        'features': features,
        'dropdown': dropdown,
        'placements': placements,
       
        
    }

    return render(request, 'index.html', context)






 


def about(request):
    slider_images = SlidersImage.objects.all()
    slider_one_images = SliderssOne.objects.all()
    slider_two_images = SliderssTwo.objects.all()
    team_members = TeamMembers.objects.all()
    aboutdropdowns = AddCourseabout.objects.all()
   
   
    
    context ={
        'slider_images': slider_images,
        'slider_one_images': slider_one_images,
        'slider_two_images': slider_two_images,
        'team_members': team_members,
        'aboutdropdowns': aboutdropdowns,
         
       
        
       

    }
    # return HttpResponse("welcome to home pages")
    # return render(request,"aboutus.html")
    return render(request, 'aboutus.html', context)
  
def course(request): 
    
    course_contents = CourseContent.objects.all().order_by('order_index')
    course_cards = FeatureCard.objects.all().order_by('number')
    workshop = Workshopnew.objects.first()  # Assuming there's only one record; adjust as necessary
    services = Servicecard.objects.all()
    coursedrop =  AddDropdownCourses.objects.all()

    context = {

         'course_contents':  course_contents,
         'course_cards': course_cards,
        'workshop': workshop,
        'services': services,
        'coursedrop': coursedrop,
     }
    # return HttpResponse("welcome to home pages")
    return render(request,"course.html",context)

# def main(request):
#     return render(request,"main.html")
# views.py


def main(request):
    return render(request, 'main.html')  # Create a simple home.html template

# def signin(request):
#     if request.method=="post":
#         username=request.post['username']
#         password=request.post['password']
#         user=authenticate(username=username,password=password)
#         if user:
#             login(request,user)
#             return redirect("main/")
#         else:
#             return HttpResponse ("Username or Password is incorrect!!!")
#     # else:
#     #     return redirect("main/")   
   
   

#     # return HttpResponse("welcome to home pages")
#     return render(request,"login.html")


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
          
            return redirect('dashboard')  # redirect to a home page after login
        else:
            messages.error(request, "Invalid username or password.")
    
    return render(request, 'login.html')
def singout(request):
    logout(request)
    return redirect('sing')

# def singup(request):
     

   
  
#     # return HttpResponse("welcome to home pages")
#     return render(request,"sinup.html")





def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        # Check if the user already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return render(request, 'signup.html')

        # Check if the email is already used
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered')
            return render(request, 'signup.html')

        # Create a new user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        # Success message to be shown after redirecting to the login page
        messages.success(request, 'Account created successfully! Please log in.')
        return redirect('login')  # Redirect to login after successful signup

    return render(request, "signup.html")

def play(request):
    slider_images = SliderImage.objects.all()
    context = {
     'slider_images': slider_images,
    }
    # return HttpResponse("welcome to home pages")
    return render(request,"play.html",context)
def dancing(request):
    # return HttpResponse("welcome to home pages")
    content = DanceSection.objects.first() 
    features =  DanceFeature.objects.all()
    courses = Course.objects.all()
    durations = Duration.objects.all()
    fees = Fee.objects.all()
    syllabus = CourseSyllabus.objects.all() 
    slider_items = CardSliderItem.objects.all()

    context={
        'content': content,
        'features': features,
        'courses': courses,
        'durations': durations,
        'fees': fees,
        'syllabus': syllabus,
        'slider_items': slider_items,
       
       
    }
    return render(request, 'dancing.html',context)

def set(request):
    # return HttpResponse("welcome to home pages")
    
    content = setSection.objects.first() 
    features =  setFeature.objects.all()
    courses = setcourse.objects.all()
    durations = setDuration.objects.all()
    fees = setFee.objects.all()
    syllabus = setCourseSyllabus.objects.all() 
    setslider_items = setCardSliderItem.objects.all()

    context={
        'content': content,
        'features': features,
        'courses': courses,
        'durations': durations,
        'fees': fees,
        'syllabus': syllabus,
        'setslider_items': setslider_items,
       
       
    }
    return render(request, 'set.html',context)
  


def singing(request):

     
    content = singingSection.objects.first() 
    features =  singingFeature.objects.all()
    courses = singingcourse.objects.all()
    durations = singingDuration.objects.all()
    fees = singingFee.objects.all()
    syllabus =  singingCourseSyllabus.objects.all() 
    singingslider_items = singingCardSliderItem.objects.all()

    context={
        'content': content,
        'features': features,
        'courses': courses,
        'durations': durations,
        'fees': fees,
        'syllabus': syllabus,
        'singingslider_items': singingslider_items,
       
       
    }
    # return HttpResponse("welcome to home pages")
    return render(request,"singing.html",context)

def costume(request):
    content = costumeSection.objects.first() 
    features =  costumeFeature.objects.all()
    courses = costumecourse.objects.all()
    durations = costumeDuration.objects.all()
    fees = costumeFee.objects.all()
    syllabus =  costumeCourseSyllabus.objects.all() 
    costumeslider_items = costumeCardSliderItem.objects.all()

    context={
        'content': content,
        'features': features,
        'courses': courses,
        'durations': durations,
        'fees': fees,
        'syllabus': syllabus,
        'costumeslider_items': costumeslider_items,
       
       
    }
    # return HttpResponse("welcome to home pages")
    

    # return HttpResponse("welcome to home pages")
    
    return render(request,"costume.html",context)
def acting(request):
    # return HttpResponse("welcome to home pages")
    
    content = ActingSection.objects.first() 
    features =  ActingFeature.objects.all()
    courses = Acting.objects.all()
    durations = ActDuration.objects.all()
    fees = ActingFee.objects.all()
    syllabus = ActingSyllabus.objects.all() 
    actslider_items = ActingCardSliderItem.objects.all()

    context={
        'content': content,
        'features': features,
        'courses': courses,
        'durations': durations,
        'fees': fees,
        'syllabus': syllabus,
        'actslider_items': actslider_items,
       
       
    }
    return render(request, 'acting.html',context)
  



def flimmaking(request):
    # return HttpResponse("welcome to home pages")

    content = flimSection.objects.first() 
    features =   flimFeature.objects.all()
    courses = flimcourse.objects.all()
    durations = flimDuration.objects.all()
    fees = flimFee.objects.all()
    syllabus = flimCourseSyllabus.objects.all() 
    flimslider_items = flimCardSliderItem.objects.all()

    context={
        'content': content,
        'features': features,
        'courses': courses,
        'durations': durations,
        'fees': fees,
        'syllabus': syllabus,
        'flimslider_items': flimslider_items,
       
       
    }
    return render(request,"flimmaking.html",context)


from dashboard.models import Activity
from dashboard.models import StatBox
from dashboard.models import StatBox1
from dashboard.models import StatBox2
from dashboard.models import StatBox3
from dashboard.models import ProfileReport



def dashboard(request):

    activities = Activity.objects.all() 
    stats = StatBox.objects.all()
    stats1 = StatBox1.objects.all()
    stats2 = StatBox2.objects.all()
    stats3 = StatBox3.objects.all() 
    reports = ProfileReport.objects.all() 
    context={
          'activities': activities,
          'stats': stats,
          'stats1': stats1,
          'stats2': stats2,
          'stats3': stats3,
          'reports': reports,
      }
    
    return render(request,"dashhome.html",context )


def dashboardcourse(request):

    dashcourses = dashCourse.objects.all()

    context={
        'dashcourses': dashcourses,
    }
    return render(request, "dashboardcourse.html", context)

    # return HttpResponse("welcome to home pages")
    
def dashhelp(request):
    
    # return HttpResponse("welcome to home pages")
    return render(request,"dashhelp.html")


from django.shortcuts import render
from dashboard.models import Assignment
from datetime import date
from dashboard.models import Event
from dashboard.models import Achievement


from dashboard.models import Activities
from dashboard.models import Workshop
from dashboard.models import StudentActivity








def dashprofile(request):
   
   ongoing_assignment = Assignment.objects.filter(status='ongoing').order_by('-deadline').first()
   upcoming_assignments = Assignment.objects.filter(status='upcoming').order_by('deadline')
   events = Event.objects.all().order_by('date')
   achievements = Achievement.objects.all()
   activities = Activities.objects.all()
   workshops = Workshop.objects.all()
   act = StudentActivity.objects.all().order_by('date')
  
   context={
        'ongoing_assignment': ongoing_assignment,
        'upcoming_assignments': upcoming_assignments,
        'events': events,
        'achievements': achievements,
        'activities': activities,
        'workshops': workshops,
        'act': act,
        
    }
    # return HttpResponse("welcome to home pages")
   return render(request,"dashprofile.html",context)



# views.py
from django.http import JsonResponse
from dashboard.models import Assignment

def get_assignments(request):
    ongoing_assignment = Assignment.objects.filter(status='ongoing').order_by('-deadline').first()
    upcoming_assignments = Assignment.objects.filter(status='upcoming').order_by('deadline')

    data = {
        'ongoing_assignment': {
            'title': ongoing_assignment.title if ongoing_assignment else '',
            'progress': ongoing_assignment.progress if ongoing_assignment else 0,
        } if ongoing_assignment else None,
        'upcoming_assignments': [
            {'title': a.title, 'deadline': a.deadline.strftime('%d %b, %Y')} for a in upcoming_assignments
        ],
    }
    return JsonResponse(data)




# def dashregiter(request):

#     if request.method == 'POST':
#         form = AdmissionForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
        
#             return render(request, 'dashregiter.html', {'success': True})
#         else:
#             return render(request, 'dashregiter.html', {'form': form,})
#     else:
#         form = AdmissionForm()
#     return render(request, 'dashregiter.html', {'form': form,})



# def dashregiter(request):

#     return render(request, 'dashregiter.html')



# from django.shortcuts import render, redirect
# from drama.models import Admission
# from django.core.files.storage import FileSystemStorage

# def dashregiter(request):
#     if request.method == 'POST':
#         admission = Admission(
#             first_name=request.POST['first-name'],
#             last_name=request.POST['last-name'],
#             age=request.POST['age'],
#             dob=request.POST['dob'],
#             gender=request.POST['gender'],
#             father_name=request.POST['father-name'],
#             father_occupation=request.POST['father-occupation'],
#             father_contact=request.POST['father-contact'],
#             permanent_address=request.POST['permanent-address'],
#             temporary_address=request.POST['temporary-address'],
#             city=request.POST['city'],
#             state=request.POST['state'],
#             country=request.POST['country'],
#             pincode=request.POST['pincode'],
#             previous_school=request.POST['previous-school'],
#             qualification=request.POST['qualification'],
#             degree_name=request.POST['degree-name'],
#             drama_training=request.POST['drama-training'],
#             theatre_experience=request.POST['theatre-experience'],
#             performance_experience=request.POST['performance-experience'],
#             special_skills=request.POST['special-skills'],
#             acting_group=request.POST['acting-group'],
#             desired_course=request.POST['desired-course'],
#             experience_level=request.POST['experience-level'],
#             photo_upload=request.FILES['photo-upload'],
#             signature_upload=request.FILES['signature-upload'],
#         )
#         admission.save()
#         return render(request, 'dashregiter.html', {'success': True})
#     return render(request, 'dashregiter.html')



# # views.py
# from django.shortcuts import render, redirect
# from drama.models import Admission
# from django.core.files.storage import FileSystemStorage

# def dashregiter (request):
#     if request.method == 'POST':
#         # Create a new form instance and populate it with data from the request
#         admission_form = Admission(
#             first_name=request.POST['first-name'],
#             last_name=request.POST['last-name'],
#             age=request.POST['age'],
#             dob=request.POST['dob'],
#             gender=request.POST['gender'],
#             father_name=request.POST['father-name'],
#             father_occupation=request.POST['father-occupation'],
#             father_contact=request.POST['father-contact'],
#             permanent_address=request.POST['permanent-address'],
#             temporary_address=request.POST['temporary-address'],
#             city=request.POST['city'],
#             state=request.POST['state'],
#             country=request.POST['country'],
#             pincode=request.POST['pincode'],
#             previous_school=request.POST['previous-school'],
#             qualification=request.POST['qualification'],
#             degree_name=request.POST['degree-name'],
#             drama_training=request.POST['drama-training'],
#             theatre_experience=request.POST['theatre-experience'],
#             performance_experience=request.POST['performance-experience'],
#             special_skills=request.POST['special-skills'],
#             acting_group=request.POST['acting-group'],
#             desired_course=request.POST['desired-course'],
#             experience_level=request.POST['experience-level'],
#             terms='terms' in request.POST
#         )

#         # Handle file uploads
#         if 'photo-upload' in request.FILES:
#             photo = request.FILES['photo-upload']
#             admission_form.photo_upload.save(photo.name, photo)
#         if 'signature-upload' in request.FILES:
#             signature = request.FILES['signature-upload']
#             admission_form.signature_upload.save(signature.name, signature)

#         # Save the form instance to the database
#         admission_form.save()

#         return render(request, 'dashregiter.html', {'success': True})

#     return render(request, 'dashregiter.html')




from drama.models import Admission

def dashregiter(request):
    success = False
    if request.method == "POST":
        first_name = request.POST.get('first-name')
        last_name = request.POST.get('last-name')
        age = request.POST.get('age')
        phone_no = request.POST.get('phone_no')
        gmail = request.POST.get('gmail')
        dob = request.POST.get('dob')
        gender = request.POST.get('gender')
        father_name = request.POST.get('father-name')
        father_occupation = request.POST.get('father-occupation')
        father_contact = request.POST.get('father-contact')
        
        permanent_address = request.POST.get('permanent-address')
        temporary_address = request.POST.get('temporary-address')
        city = request.POST.get('city')
        state = request.POST.get('state')
        country = request.POST.get('country')
        pincode = request.POST.get('pincode')
        
        previous_school = request.POST.get('previous-school')
        qualification = request.POST.get('qualification')
        degree_name = request.POST.get('degree-name')
        
        drama_training = request.POST.get('drama-training')
        theatre_experience = request.POST.get('theatre-experience')
        performance_experience = request.POST.get('performance-experience')
        special_skills = request.POST.get('special-skills')
        acting_group = request.POST.get('acting-group')
        
        desired_course = request.POST.get('desired-course')
        experience_level = request.POST.get('experience-level')
        
        photo_upload = request.FILES.get('photo-upload')
        signature_upload = request.FILES.get('signature-upload')
        
        # Save data to the database
        admission = Admission.objects.create(
            first_name=first_name,
            last_name=last_name,
            age=age,
            phone_no=phone_no,
            gmail=gmail,
            dob=dob,
            gender=gender,
            father_name=father_name,
            father_occupation=father_occupation,
            father_contact=father_contact,
            permanent_address=permanent_address,
            temporary_address=temporary_address,
            city=city,
            state=state,
            country=country,
            pincode=pincode,
            previous_school=previous_school,
            qualification=qualification,
            degree_name=degree_name,
            drama_training=drama_training,
            theatre_experience=theatre_experience,
            performance_experience=performance_experience,
            special_skills=special_skills,
            acting_group=acting_group,
            desired_course=desired_course,
            experience_level=experience_level,
            photo_upload=photo_upload,
            signature_upload=signature_upload
        )
        success = True
        # admission.save()
        return render(request, 'dashregiter.html', {'success': success})
    
    return render(request, 'dashregiter.html', {'success': success})





# def dashregister(request):
    
#     if request.method == 'POST':
#             first_name=request.POST.get['first_name'],
#             last_name=request.POST.get['last_name'],
#             dob=request.POST.get['dob'],
#             gender=request.POST.get['gender'],
#             contact=request.POST.get['contact'],
#             email=request.POST.get['email'],
#             father_name=request.POST.get['father_name'],
#             father_occupation=request.POST.get['father_occupation'],
#             father_mobile=request.POST.get['father_mobile'],
#             mother_name=request.POST.get['mother_name'],
#             mother_occupation=request.POST.get['mother_occupation'],
#             mother_mobile=request.POST.get['mother_mobile'],
#             permanent_address=request.POST.get['permanent_address'],
#             temporary_address=request.POST.get('temporary_address', ''),
#             street_address=request.POST.get['street_address'],
#             pincode=request.POST.get['pincode'],
#             state=request.POST.get['state'],
#             city=request.POST.get['city'],
#             country=request.POST.get['country'],
#             previous_school=request.POST.get['previous_school'],
#             qualification=request.POST.get['qualification'],
#             degree_name=request.POST.get['degree_name'],
#             previous_training=request.POST.get('previous_training', ''),
#             theatre_experience=request.POST.get('theatre_experience', ''),
#             performance_experience=request.POST.get('performance_experience', ''),
#             special_skills=request.POST.get('special_skills', ''),
#             acting_group=request.POST.get('acting_group', ''),
#             desired_course=request.POST.get['desired_course'],
#             experience_level=request.POST.get['experience_level'],
#             photo=request.FILES.get['photo'],
#             drama_certificate=request.FILES.get['drama_certificate'],
        
#             admission = Admission(
#             first_name=first_name,
#             last_name=last_name,
#             dob=dob,
#             gender=gender,
#             contact=contact,
#             email=email,
#             father_name=father_name,         
#             father_occupation=father_occupation,
#             father_mobile=father_mobile,
#             mother_name=mother_name,
#             mother_occupation=mother_occupation,
#             mother_mobile=mother_mobile,
#             permanent_address=permanent_address,
#             temporary_address=temporary_address,
#             street_address=street_address,
#             pincode=pincode,
#             state=state,
#             city=city,
#             country=country,
#             previous_school=previous_school,
#             qualification=qualification,
#             degree_name=degree_name,
#             previous_training=previous_training,
#             theatre_experience=theatre_experience,
#             performance_experience=performance_experience,
#             special_skills=special_skills, 
#             acting_group=acting_group,
#             desired_course=desired_course,
#             experience_level=experience_level,
#             photo=photo,
#             drama_certificate=drama_certificate
#         )
#             admission.save()
#             messages.success(request, "Your application is approved!")
#             return redirect('dash')  # Redirect after successful submission
    

    
  


#     # return HttpResponse("welcome to home pages")
#     return render(request,'dashregister.html')
from dashboard.models import Teacher
def dashteacher(request):

    teachers = Teacher.objects.all()


    context={
        'teachers': teachers
      
    }
  
   
    
    
    # return HttpResponse("welcome to home pages")
    return render(request,"dashteacher2.html",context)


from update.models import Profile

def dashupdate(request):
    profile = Profile.objects.first()  # Assuming there's only one profile; adjust as needed
    success_form = False

    if request.method == 'POST':
        profile.Name = request.POST.get('Name')
        profile.email = request.POST.get('email')
        profile.phone_no = request.POST.get('phone_no')
        profile.address = request.POST.get('address')
        profile.profile_pic = request.FILES.get('profile_pic')
        
        profile.save()
        success_form = True

        return render(request, 'dashupdate.html', {'profile': profile, 'success_form': success_form})



    # return render(request, 'dashupdate.html', {'form': form,'success_form ': success_form})

    
    # return HttpResponse("welcome to home pages")
    # return render(request,"dashupdate.html")
# def contact(request):
    
#     # return HttpResponse("welcome to home pages")
#     return render(request,"contacts.html")
# views.py

# from contact.models import contacten


# views.py
# from django.shortcuts import render, redirect
from contact.forms import ContactForm

def contact(request):
    form_submitted = False
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            form_submitted = True
    else:
        form = ContactForm()

    return render(request, 'contacts.html', {'form': form, 'form_submitted': form_submitted})




def success(request):
    return render(request, 'sucess.html')
# def saveEnquiry(request):
#     n=''
#     if request.method=="post":
#       first_name=request.POST.get('first_name')
#       last_name=request.POST.get(' last_name')
#       email=request.POST.get('email')
#       mobile_number=request.POST.get('mobile_number')
#       message=request.POST.get('message')
#       data_en=contacten( first_name=first_name, last_name=last_name , email= email,  mobile_number=mobile_number, message=message)     
#       data_en.save()
#       n='data are sucessfully inserted'
  
#     return render(request,"contacts.html",{'n':n})

def courseme(request):
    return HttpResponse("course pate")


# def payment(request):
#     return render(request, 'payment.html')

# def paynow(request):
#     return render(request, 'paynow.html')

# # views.py
# import razorpay
# from django.conf import settings


# from django.shortcuts import render, redirect, get_object_or_404
# from django.http import JsonResponse
# from payment.models import Payment

# # Initialize Razorpay client
# # razorpay_client = razorpay.Client(auth=(settings.rzp_test_Z2t2CxDto3obxk, settings.PdIQAOBRyzreSUEE8WXzuHkY))
# # razorpay_client = razorpay.Client(auth=(settings.rzp_test_Z2t2CxDto3obxk, settings.PdIQAOBRyzreSUEE8WXzuHkY))


# razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_API_KEY, settings.RAZORPAY_API_SECRET))


# def payment_page(request):
#     payments = Payment.objects.all()
#     return render(request, "payment.html", {"payments": payments})

# def create_order(request, payment_id):
#     payment = get_object_or_404(Payment, id=payment_id)
#     amount = int(payment.total_fees * 100)  # Amount in paisa

#     # Create Razorpay Order
#     razorpay_order = razorpay_client.order.create({
#         "amount": amount,
#         "currency": "INR",
#         "payment_capture": 1
#     })
#     payment.razorpay_payment_id = razorpay_order['id']
#     payment.save()

#     return JsonResponse({
#         "razorpay_order_id": razorpay_order['id'],
#         "razorpay_api_key": settings.rzp_test_Z2t2CxDto3obxk,
#         "amount": amount,
#         "currency": "INR"
#     })

# def payment_success(request):
#     if request.method == "POST":
#         razorpay_payment_id = request.POST.get('razorpay_payment_id')
#         razorpay_order_id = request.POST.get('razorpay_order_id')
#         razorpay_signature = request.POST.get('razorpay_signature')

#         # Verify Razorpay Signature
#         params_dict = {
#             'razorpay_order_id': razorpay_order_id,
#             'razorpay_payment_id': razorpay_payment_id,
#             'razorpay_signature': razorpay_signature
#         }
#         try:
#             razorpay_client.utility.verify_payment_signature(params_dict)

#             # Update payment status
#             payment = Payment.objects.get(razorpay_payment_id=razorpay_order_id)
#             payment.status = "Complete"
#             payment.pending_fees = 0
#             payment.save()
#             return JsonResponse({"status": "success"})
#         except razorpay.errors.SignatureVerificationError:
#             return JsonResponse({"status": "failure"})

#     return redirect("payment")


import razorpay
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from payment.models import Payment
from django.views.decorators.csrf import csrf_exempt


import logging

logger = logging.getLogger(__name__)

# Initialize Razorpay client
razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_API_KEY, settings.RAZORPAY_API_SECRET))

def payment_page(request):
    payments = Payment.objects.all()
    return render(request, "payment.html", {"payments": payments})



# def create_order(request, payment_id):
#     payment = get_object_or_404(Payment, id=payment_id)
#     amount = int(payment.total_fees * 100)  # Amount in paisa

#     # Create Razorpay Order
#     razorpay_order = razorpay_client.order.create({
#         "amount": amount,
#         "currency": "INR",
#         "payment_capture": 1
#     })
#     payment.razorpay_payment_id = razorpay_order['id']
#     payment.save()

#     return JsonResponse({
#         "razorpay_order_id": razorpay_order['id'],
#         "razorpay_api_key": settings.RAZORPAY_API_KEY,
#         "amount": amount,
#         "currency": "INR"
#     })


def create_order(request, payment_id):
    payment = get_object_or_404(Payment, id=payment_id)
    amount = int(payment.total_fees * 100)  # Convert to paisa

    # Create Razorpay Order
    razorpay_order = razorpay_client.order.create({
        "amount": amount,
        "currency": "INR",
        "payment_capture": 1,
    })
    payment.razorpay_order_id = razorpay_order['id']  # Save the Razorpay Order ID
    payment.save()  # Ensure this is saved in the database

    return JsonResponse({
        "razorpay_order_id": razorpay_order['id'],
        "razorpay_api_key": settings.RAZORPAY_API_KEY,
        "amount": amount,
        "currency": "INR",
    })


@csrf_exempt
def payment_success(request):
    if request.method == "POST":
        import json
        data = json.loads(request.body)
        razorpay_payment_id = data.get('razorpay_payment_id')
        razorpay_order_id = data.get('razorpay_order_id')
        razorpay_signature = data.get('razorpay_signature')

        try:
            # Verify Razorpay signature
            params_dict = {
                'razorpay_order_id': razorpay_order_id,
                'razorpay_payment_id': razorpay_payment_id,
                'razorpay_signature': razorpay_signature,
            }
            razorpay_client.utility.verify_payment_signature(params_dict)

            # Update payment status
            payment = Payment.objects.get(razorpay_order_id=razorpay_order_id)
            payment.status = Payment.COMPLETE
            payment.pending_fees = 0  # Assuming the full payment is done
            payment.razorpay_payment_id = razorpay_payment_id
            payment.save()

            return JsonResponse({"status": "success"})
        except Payment.DoesNotExist:
            logger.error("Payment object not found for Razorpay order ID")
            return JsonResponse({"status": "failure", "message": "Payment object not found."})
        except razorpay.errors.SignatureVerificationError as e:
            logger.error(f"Signature verification failed: {str(e)}")
            return JsonResponse({"status": "failure", "message": str(e)})
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return JsonResponse({"status": "failure", "message": str(e)})

    return JsonResponse({"status": "error", "message": "Invalid request"})


# def payment_success(request):
#     if request.method == "POST":
#         razorpay_payment_id = request.POST.get('razorpay_payment_id')
#         razorpay_order_id = request.POST.get('razorpay_order_id')
#         razorpay_signature = request.POST.get('razorpay_signature')

#         # Verify Razorpay Signature
#         params_dict = {
#             'razorpay_order_id': razorpay_order_id,
#             'razorpay_payment_id': razorpay_payment_id,
#             'razorpay_signature': razorpay_signature
#         }
#         try:
#             razorpay_client.utility.verify_payment_signature(params_dict)

#             # Update payment status
#             payment = Payment.objects.get(razorpay_payment_id=razorpay_order_id)
#             payment.status = "Complete"
#             payment.pending_fees = 0
#             payment.save()
#             return JsonResponse({"status": "success"})
#         except razorpay.errors.SignatureVerificationError:
#             return JsonResponse({"status": "failure"})

#     return redirect("payment_page") 



# @csrf_exempt
# def payment_success(request):
#     if request.method == "POST":
#         import json
#         data = json.loads(request.body)
#         razorpay_payment_id = data.get('razorpay_payment_id')
#         razorpay_order_id = data.get('razorpay_order_id')
#         razorpay_signature = data.get('razorpay_signature')

#         # Verify Razorpay signature
#         try:
#             params_dict = {
#                 'razorpay_order_id': razorpay_order_id,
#                 'razorpay_payment_id': razorpay_payment_id,
#                 'razorpay_signature': razorpay_signature,
#             }
#             razorpay_client.utility.verify_payment_signature(params_dict)

#             # Fetch the payment entry based on Razorpay order ID
#             payment = Payment.objects.get(razorpay_order_id=razorpay_order_id)

#             # Update the payment status and pending fees
#             payment.status = Payment.COMPLETE  # Set status to "Complete"
#             payment.pending_fees = 0  # Update pending fees to 0
#             payment.razorpay_payment_id = razorpay_payment_id  # Store Razorpay payment ID
#             payment.save()

#             return JsonResponse({"status": "success"})
#         except Payment.DoesNotExist:
#             return JsonResponse({"status": "failure", "message": "Payment not found"})
#         except razorpay.errors.SignatureVerificationError:
#             return JsonResponse({"status": "failure", "message": "Invalid signature"})

#     return JsonResponse({"status": "error", "message": "Invalid request"})

# import logging

# logger = logging.getLogger(__name__)

# @csrf_exempt
# def payment_success(request):
#     if request.method == "POST":
#         import json
#         data = json.loads(request.body)
#         razorpay_payment_id = data.get('razorpay_payment_id')
#         razorpay_order_id = data.get('razorpay_order_id')
#         razorpay_signature = data.get('razorpay_signature')

#         try:
#             # Verify Razorpay signature
#             params_dict = {
#                 'razorpay_order_id': razorpay_order_id,
#                 'razorpay_payment_id': razorpay_payment_id,
#                 'razorpay_signature': razorpay_signature
#             }
#             razorpay_client.utility.verify_payment_signature(params_dict)

#             # Update Payment Status
#             payment = Payment.objects.get( razorpay_order_id = razorpay_order_id )
#             payment.status = "Complete"
#             payment.pending_fees = 0
#             payment.razorpay_payment_id = razorpay_payment_id
#             payment.save()

#             return JsonResponse({"status": "success"})
#         except Payment.DoesNotExist:
#             return JsonResponse({"status": "failure", "message": "Payment object not found."})
#         except razorpay.errors.SignatureVerificationError as e:
#             return JsonResponse({"status": "failure", "message": str(e)})

#     return JsonResponse({"status": "error", "message": "Invalid request"})



def generate_receipt(request, payment_id):
    payment = get_object_or_404(Payment, id=payment_id)
    # You can create a simple HTML receipt template for printing here
    return render(request, "paynow.html", {"payment": payment})
