from django.shortcuts import render, redirect, HttpResponse
from . import models


def index(request):
    return render(request, 'index.html')


from django.http import HttpResponse
from django.shortcuts import render
from . import models

def alif(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone = request.POST.get('phone')
        gender = request.POST.get('gender')
        device_name = request.POST.get('name')  # Consider using a separate field if different
        image = request.FILES.get('image')  # ✅ Correct way to handle file uploads

        if models.Dex.objects.filter(Email=email).exists():
            alert = "<script>alert('Email already exists!!');window.location.href='/register/';</script>"
            return HttpResponse(alert)
        else:
            user = models.Dex(
                Name=name,
                Email=email,
                password=password,
                phone=phone,
                gender=gender,
                device_name=device_name,
                image=image
            )
            user.save()
            alert = "<script>alert('Registration successful!');window.location.href='/login/';</script>"
            return HttpResponse(alert)
    else:
        return render(request, 'register.html')


def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = models.Dex.objects.filter(Email=email, password=password).first()
        if user:
            request.session['email'] = email
            return redirect('home')
        else:
            alert = "<script>alert('Invalid credentials');window.location.href='/register/';</script>"
            return HttpResponse(alert)
    else:
        return render(request, 'login.html')


def home(request):
    return render(request, 'home.html')


def profile(request):
    if 'email' in request.session:
        semail = request.session['email']
        try:
            user = models.Dex.objects.get(Email=semail)
            return render(request, 'profile.html', {'os': user})
        except models.Dex.DoesNotExist:
            alert = "<script>alert('Profile not found!');window.location.href='/login/';</script>"
            return HttpResponse(alert)
    else:
        alert = "<script>alert('Please login first.');window.location.href='/login/';</script>"
        return HttpResponse(alert)


def editprofile(request):
    if 'email' in request.session:
        semail = request.session['email']
        try:
            user = models.Dex.objects.get(Email=semail)
            if request.method == 'POST':
                user.Name = request.POST.get('name')
                user.Email = request.POST.get('email')
                user.password = request.POST.get('password')
                user.phone = request.POST.get('phone')
                user.gender = request.POST.get('gender')
                user.device_name = request.POST.get('dname')
                user.save()
                alert = "<script>alert('Profile updated successfully!');window.location.href='/profile/';</script>"
                return HttpResponse(alert)
            else:
                return render(request, 'editprofile.html', {'us': user})
        except models.Dex.DoesNotExist:
            alert = "<script>alert('User not found!');window.location.href='/profile/';</script>"
            return HttpResponse(alert)
    alert = "<script>alert('Please login first!');window.location.href='/login/';</script>"
    return HttpResponse(alert)


def vivo(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone = request.POST.get('phone')
        model_number = request.POST.get('model_number')
        serial_number = request.POST.get('serial_number')
        IMEI_number = request.POST.get('IMEI_number')
        image = request.FILES.get('image')

        if models.vivo.objects.filter(Email=email).exists():
            alert = "<script>alert('Email already exists!');window.location.href='/register2/';</script>"
            return HttpResponse(alert)
        else:
            user = models.vivo(Name=name, Email=email, password=password, phone=phone,
                               model_number=model_number, serial_number=serial_number, IMEI_number=IMEI_number,  image=image)
            user.save()
            alert = "<script>alert('Registration successful!');window.location.href='/login2/';</script>"
            return HttpResponse(alert)
    else:
        return render(request, 'register2.html')


def login2(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = models.vivo.objects.filter(Email=email, password=password).first()
        if user:
            request.session['email'] = email
            return redirect('home2')
        else:
            alert = "<script>alert('Invalid credentials!');window.location.href='/register2/';</script>"
            return HttpResponse(alert)
    else:
        return render(request, 'login2.html')


def home2(request):
    return render(request, 'home2.html')


def profile2(request):
    if 'email' in request.session:
        semail = request.session['email']
        try:
            user = models.vivo.objects.get(Email=semail)
            return render(request, 'profile2.html', {'os': user})
        except models.vivo.DoesNotExist:
            alert = "<script>alert('Profile not found!');window.location.href='/register2/';</script>"
            return HttpResponse(alert)
    else:
        alert = "<script>alert('Please login first.');window.location.href='/register2/';</script>"
        return HttpResponse(alert)


def editprofile2(request):
    if 'email' in request.session:
        semail = request.session['email']
        try:
            user = models.vivo.objects.get(Email=semail)
            if request.method == 'POST':
                user.Name = request.POST.get('name')
                user.Email = request.POST.get('email')
                user.password = request.POST.get('password')
                user.phone = request.POST.get('phone')
                user.gender = request.POST.get('gender')
                user.model_number = request.POST.get('model_number')
                user.serial_number = request.POST.get('serial_number')
                user.IMEI_number = request.POST.get('imei_number')
                user.save()
                alert = "<script>alert('Profile updated successfully!');window.location.href='/profile2/';</script>"
                return HttpResponse(alert)
            else:
                return render(request, 'editprofile2.html', {'us': user})
        except models.vivo.DoesNotExist:
            alert = "<script>alert('User not found!');window.location.href='/profile2/';</script>"
            return HttpResponse(alert)
    alert = "<script>alert('Please login first!');window.location.href='/login2/';</script>"
    return HttpResponse(alert)




from django.shortcuts import render, redirect
from .models import Complaint, Dex
from django.http import HttpResponse

# View to display and create a complaint
def submit_complaint(request):
    if request.method == "POST":
        user_name = request.POST.get('name')
        user_email = request.POST.get('email')
        complaint_text = request.POST.get('complaint')
        complaint_image = request.FILES.get('image')  # Get the uploaded image

        # Check if user exists
        try:
            user = Dex.objects.get(Email=user_email)
        except Dex.DoesNotExist:
            return HttpResponse("User not found, please register first.", status=404)

        # Create a new complaint with image (if provided)
        new_complaint = Complaint.objects.create(
            user=user,
            complaint_text=complaint_text,
            image=complaint_image
        )
        new_complaint.save()
        alert = "<script>alert('complaint Submited');window.location.href='/view_complaints/';</script>"
        return HttpResponse(alert)
        
    return render(request, 'submit_complaint.html')

def view_complaints(request):
    complaints = Complaint.objects.all()
    return render(request, 'view_complaints.html', {'complaints': complaints})


from django.shortcuts import render, redirect, get_object_or_404

def edit_complaint(request, complaint_id):
    complaint = get_object_or_404(Complaint, id=complaint_id)  # Get the complaint by ID
    if request.method == "POST":
        complaint_text = request.POST.get('complaint_text')
        image = request.FILES.get('image')  # Optionally, handle file upload for image

        complaint.complaint_text = complaint_text
        if image:
            complaint.image = image
        complaint.save()  # Save updated complaint

        return redirect('view_complaints')  # Redirect to the complaints list

    return render(request, 'edit_complaint.html', {'complaint': complaint})

# View to delete a specific complaint
def delete_complaint(request, complaint_id):
    complaint = get_object_or_404(Complaint, id=complaint_id)  # Get the complaint by ID
    complaint.delete()  # Delete the complaint

    return redirect('view_complaints')

    
def mobile_service(request):
    return render(request, 'mobile_service.html')