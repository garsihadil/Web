from django.urls import path
from .views import AddSpecialityView, detailDoctor, detailSpecialities, home, listDoctors, listSpecialities

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    path('specialities/', listSpecialities, name='listSpecialities'),
    path('specialities/add/', AddSpecialityView.as_view(), name='addSpeciality'),
    path('specialities/<int:speciality_id>/', detailSpecialities, name='detailSpeciality'),
    path('doctors/', listDoctors, name='listDoctors'),
    path('doctors/<int:doctor_id>/', detailDoctor, name='detailDoctor'),
]