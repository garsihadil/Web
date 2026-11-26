from datetime import timedelta

from django.contrib import admin
from django.utils import timezone 

from .models import Appointment


@admin.action(description="Make them confirmed")
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')



@admin.action(description="Make them cancelled")
def cancelled_appointments(modeladmin, request, queryset):
    queryset.update(status='CANCELED')



class DateRangeFilter(admin.SimpleListFilter):
    title = "date"
    parameter_name = "periode"

    def lookups(self, request, model_admin):
        return (('today', "Aujourd'hui"), ('week', "Cette semaine"), ('upcoming', "À venir"))

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            return queryset.filter(appointment_date__date__range=(start, start + timedelta(days=6)))
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())
        return queryset


@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    list_display = ("reason", "status", "duration_minutes", "appointment_date", "doctor", "patient")
    list_filter = ('status', 'appointment_date', 'doctor', DateRangeFilter) 
    search_fields = ('patient__username', 'doctor__username',
                     'patient__last_name', 'patient__national_id',  
                     'doctor__last_name', 'doctor__license_number')  
    list_editable = ('status',)
    ordering = ('-appointment_date',)
    readonly_fields = ("created_at", "updated_at") 
    actions = [confirmed_appointments, cancelled_appointments]  
    fieldsets = (
        ('Description', {"fields": ("reason", "status", "prescription")}),
        ('Date + Duration', {"fields": ("appointment_date", "duration_minutes")}),
        ('Patients/Doctors', {"fields": ("doctor", "patient")}),
        ('Planification', {"fields": ("created_at", "updated_at")}),
    )



class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0