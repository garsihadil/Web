from django.shortcuts import render

from django.http import Http404, HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .models import Doctor, Speciality 

def home(request, name):
    return HttpResponse(f"Hello {name}! Welcome to the home page.")


def listSpecialities(request):
    liste = Speciality.objects.all()
    return render(request, 'accounts/liste.html', {'specialities': liste})

def listDoctors(request):
    liste = Doctor.objects.all()
    return render(request, 'accounts/liste_doctors.html', {'doctors': liste})


def detailSpecialities(request, speciality_id):
        try:
            speciality = Speciality.objects.get(pk=speciality_id)
            liste_doctors = speciality.doctors.all()
        except Speciality.DoesNotExist:
            raise Http404("Speciality does not exist")

        return render(request, 'accounts/detail_specialities.html', {'speciality': speciality, 'doctors': liste_doctors})

def detailDoctor(request, doctor_id):
    try:
        doctor = Doctor.objects.get(pk=doctor_id)
    except Doctor.DoesNotExist:
        raise Http404("Doctor does not exist")
    return render(request, 'accounts/detail_doctor.html', {'doctor': doctor})


class AddSpecialityView(CreateView):
    model = Speciality
    fields = ['name', 'description']
    template_name = 'accounts/add_speciality.html'
    success_url = reverse_lazy('listSpecialities')