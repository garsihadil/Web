from django.utils import timezone
from django.core.exceptions import ValidationError

from django.db import models

# Create your models here.
class Appointment(models.Model):
    reason = models.TextField()
    prescrciption = models.FileField(
        blank=True,
        upload_to='prescriptions/',
    )

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELED = 'CANCELED', 'Annulé'

    status = models.CharField(choices=Status.choices, default=Status.PENDING, max_length=10)
    #status = models.CharField(choices=[(status, status.label) for status in Status], default=Status.PENDING, max_length=10)
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE, related_name='appointments')
    patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, related_name='appointments')

    def clean(self):
        modified_date=self._state.adding or not (
            Appointment.objects.filter(pk=self.pk, appointment_date=self.appointment_date).exists()
        )
        if modified_date and self.appointment_date and self.appointment_date <= timezone.now():
            raise ValidationError("La date du rendez-vous doit être dans le futur.")

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['patient', 'doctor', 'appointment_date'],
                name='unicite_patient_doctor_date',
            ),
        ]


    def __str__(self):
        return f"Appointment {self.id} - {self.patient.username} with {self.doctor.username} on {self.appointment_date}"