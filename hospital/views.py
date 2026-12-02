from django.shortcuts import render,redirect,get_object_or_404

from .models import Doctor,Patient,Contact

from .forms import DoctorForm,PatientForm,ContactForm

def home(request):

    return render(request,"home.html")

def about(request):

    return render(request,"about.html")

def contact(request):

    form=ContactForm()

    if request.method=="POST":

        form=ContactForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("contact")

    return render(request,"contact.html",{"form":form})

def doctor_list(request):

    doctors=Doctor.objects.all()

    return render(request,"doctor_list.html",{"doctors":doctors})

def booking(request):

    form=PatientForm()

    if request.method=="POST":

        form=PatientForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("doctor_list")

    return render(request,"booking.html",{"form":form})



def dashboard(request):

    doctor_count=Doctor.objects.count()

    patient_count=Patient.objects.count()

    message_count=Contact.objects.count()

    context={

        "doctor_count":doctor_count,

        "patient_count":patient_count,

        "message_count":message_count,

    }

    return render(request,"dashboard.html",context)

def admin_doctor(request):

    doctors=Doctor.objects.all()

    return render(request,"admindoctor_list.html",{"doctors":doctors})

def add_doctor(request):

    form=DoctorForm()

    if request.method=="POST":

        form=DoctorForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("admin_doctor")

    return render(request,"doctor_form.html",{"form":form})


def edit_doctor(request,id):

    doctor=get_object_or_404(Doctor,id=id)

    form=DoctorForm(instance=doctor)

    if request.method=="POST":

        form=DoctorForm(request.POST,instance=doctor)

        if form.is_valid():

            form.save()

            return redirect("admin_doctor")

    return render(request,"doctor_form.html",{"form":form})


def delete_doctor(request,id):

    doctor=get_object_or_404(Doctor,id=id)

    if request.method=="POST":

        doctor.delete()

        return redirect("admin_doctor")

    return render(request,"delete_doctor.html",{"doctor":doctor})


def patient_list(request):

    patients=Patient.objects.all()

    return render(request,"patient_list.html",{"patients":patients})


def message_list(request):

    messages=Contact.objects.all()

    return render(request,"messages.html",{"messages":messages})