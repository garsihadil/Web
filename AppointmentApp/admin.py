from django.contrib import admin

from .models import Appointment

# Register your models here.
#admin.site.register(Appointment)

@admin.action(description="Make them confirmed")
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')

    


@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions = [confirmed_appointments]
    list_display = ("reason", "status","duration_minutes", "appointment_date", "doctor", "patient")
    list_filter = ('status', 'appointment_date')
    search_fields = ('patient__username', 'doctor__username')
    list_editable = ('status',)
    ordering = ('-appointment_date',)
    fieldsets = (
        ('Description', {
            'fields': ("reason", "prescrciption", "status"),
        }),
        ('Date + Duration', {
            'fields': ("appointment_date", "duration_minutes"),
        }),
        ('Participants', {
            'fields': ("doctor", "patient"),
        }),
        ('Planification', {
            'fields': ("created_at", "updated_at"),
        }),
    )
    readonly_fields = ("created_at", "updated_at")