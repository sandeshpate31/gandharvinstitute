"""
URL configuration for gandharvinstitute project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

"""
URL configuration for Gandharva Natyakalasaskar Institute.
"""

from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from . import views


urlpatterns = [

    # Admin
    path('admin/', admin.site.urls),

    # Main Website
    path('', views.homepage, name='home'),
    path('main/', views.main, name='main'),
    path('about/', views.about, name='aboutus'),
    path('course/', views.course, name='course'),
    path('contact/', views.contact, name='contact'),

    # Authentication
    path('login/', views.login_view, name='login'),
    path('sing/', views.signup_view, name='sing'),
    path('singout/', views.singout, name='singout'),

    # Performing Arts
    path('play/', views.play, name='play'),
    path('dancing/', views.dancing, name='dancing'),
    path('acting/', views.acting, name='acting'),
    path('singing/', views.singing, name='singing'),
    path('costume/', views.costume, name='costume'),
    path('set/', views.set, name='set'),
    path('flimmaking/', views.flimmaking, name='flimaking'),

    # Student Dashboard
    path('dash/', views.dashboard, name='dashboard'),
    path('dashcourse/', views.dashboardcourse, name='dashboardcourse'),
    path('dashprofile/', views.dashprofile, name='profile'),
    path('dashregiter/', views.dashregiter, name='dashregiter'),
    # Registration URL aliases
    path('dashregister/', views.dashregiter, name='dashregister'),
    path('dashregister', views.dashregiter, name='dashregister_no_slash'),

    path('dashtrainer/', views.dashteacher, name='teacher'),
    path('dashupdate/', views.dashupdate, name='update'),
    path('dashhelp/', views.dashhelp, name='help'),

    # Payment and Receipt
    path('success/', views.success, name='success'),
    path('payment_page/', views.payment_page, name='payment_page'),
    path(
        'create_order/<int:payment_id>/',
        views.create_order,
        name='create_order'
    ),
    path(
        'payment_success/',
        views.payment_success,
        name='payment_success'
    ),
    path(
        'generate_receipt/<int:payment_id>/',
        views.generate_receipt,
        name='generate_receipt'
    ),

    # Course
    path('course-me/', views.courseme, name='courseme'),

]


# Media files during local development
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
