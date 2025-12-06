from django.shortcuts import render
from django.contrib.auth import logout
from django.shortcuts import redirect

def index_view(request):
    return render(request, 'index.html')


def about_view(request):
    return render(request, 'about.html')


def base_view(request):
    return render(request, 'base.html')


def contact_view(request):
    return render(request, 'contact.html')


def feature_view(request):
    return render(request, 'feature.html')


def project_view(request):
    return render(request, 'project.html')


def service_view(request):
    return render(request, 'service.html')


def team_view(request):
    return render(request, 'team.html')


def testimonial_view(request):
    return render(request, 'testimonial.html')


def four_view(request):
    return render(request, '404.html')


def logout_view(request):
    logout(request)
    return redirect('signin')