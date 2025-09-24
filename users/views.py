from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User,Ride
from django.shortcuts import render
from django.contrib import messages


def home(request):
    return render(request, 'home.html')

def login(request):
    error = None
    if request.method == "POST":
        unm = request.POST['username']
        ps = request.POST['password']
        try:
            user = User.objects.get(username=unm, password=ps)
            messages.success(request, "Login successful!")
           
            return redirect('user_dashboard')
        except User.DoesNotExist:
            error = "Invalid username or password."
            messages.error(request, error)
    return render(request, 'login.html', {'error': error})

def register(request):
    if request.method == "POST":
        fnm = request.POST['firstname']
        lnm = request.POST['lastname']
        unm = request.POST['username']
        email = request.POST['email']
        ps = request.POST['password']
        usr = User(firstname=fnm, lastname=lnm, username=unm, email=email, password=ps)
        usr.save()
        messages.info(request, "You Have Registered Successfully. To Continue, Login.")
        return redirect('login')
    return render(request, "register.html")

def logout_view(request):
   
    request.session.flush()
    messages.info(request, "You have been logged out.")
    return redirect('home')

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")
        
        messages.success(request, "Your message has been sent successfully!")
    return render(request, "contact.html")


def dashboard(request):
    return render(request, 'dashboard.html')
def search_ride(request):
    if request.method == "POST":
        source = request.POST.get("source")
        destination = request.POST.get("destination")
        plan = request.POST.get("plan")

        sample_rides = [
             {"driver_name": "Ramesh Kumar", "time": "8:30 AM", "vehicle": "Swift - TN09AB1234", "seats": 3},
             {"driver_name": "Aman Singh", "time": "9:00 AM", "vehicle": "Innova - KA05BC5678", "seats": 2},
             {"driver_name": "Amit Roy", "time": "9:30 AM", "vehicle": "Ertiga - DL08DE9080", "seats": 4}
         ]
        #sample_rides=Ride(driver=driver_name,tm=time,vh=vehicle,seat=seats)
        return render(request, 'ride_results.html', {
            'source': source,
            'destination': destination,
            'plan': plan,
            'rides': sample_rides
        })
    return render(request, 'ride_results.html')
def user_dashboard(request):
    return render(request, 'user_dashboard.html')
# def ride_results(request):
#     if request.method == "POST":
#         source = request.POST.get("source")
#         destination = request.POST.get("destination")
#         plan = request.POST.get("plan")

        
#         sample_rides = [
#             {"driver_name": "Ramesh Kumar", "time": "8:30 AM", "vehicle": "Swift - TN09AB1234", "seats": 3},
#             {"driver_name": "Anjali Singh", "time": "9:00 AM", "vehicle": "Innova - KA05BC5678", "seats": 2},
#             {"driver_name": "Amit Roy", "time": "9:30 AM", "vehicle": "Ertiga - DL08DE9080", "seats": 4}
#         ]

        
#         return render(request, 'ride_results.html', {
#             'source': source,
#             'destination': destination,
#             'plan': plan,
#             'rides': sample_rides  
#         })

#     return redirect('search_ride')
def terms(request):
    return render(request, 'terms.html')

def privacy(request):
    return render(request, 'privacy.html')
def hr(request):
    return render(request, 'hr.html')
def ride_results(request):  
    return render(request, 'ride_results.html')
def adm(request):
    return render(request,'adm.html')
def maintain(request):
    return render(request,'maintain.html')
def route(request):
    return render(request,'route.html')
def finance(request):
    return render(request, 'finance.html')
def quality(request):
    return render(request,'quality.html')
def movement(request):
    return render(request, 'movement.html')