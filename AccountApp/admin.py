from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Doctor, Patient, Speciality, User
from AppointmentApp.models import Appointment

# Register your models here.


@admin.action(description="Activer les comptes sélectionnés")
def activate_accounts(modeladmin, request, queryset):
    queryset.update(is_active=True)


@admin.action(description="Désactiver les comptes sélectionnés")
def deactivate_accounts(modeladmin, request, queryset):
    queryset.update(is_active=False)


class UserPersoClass(UserAdmin):
    list_display = ('username', 'last_name', 'first_name', 'email', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active', 'groups')
    search_fields = ('username', 'last_name', 'first_name', 'email')
    ordering = ('username',)
    actions = [activate_accounts, deactivate_accounts]
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {"fields": ("first_name", "last_name", "email")}),
    )
admin.site.register(User, UserPersoClass)


#class AppointmentStacked(admin.TabularInline):
class AppointmentStacked(admin.StackedInline):

    model = Appointment
    extra = 1


class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked]
    list_display = ('last_name', 'first_name', 'license_number', 'phone', 'is_active')
    list_filter = ('specialities', 'is_active')
    search_fields = ('license_number', 'last_name', 'first_name')
    ordering = ('last_name',)
    filter_horizontal = ('specialities',)
    readonly_fields = ('created_at', 'updated_at')
    actions = [activate_accounts, deactivate_accounts]
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email", "is_active")}),
        ("Médecin", {"fields": ("license_number", "phone", "specialities")}),
        ("Suivi", {"fields": ("created_at", "updated_at")}),
    )
admin.site.register(Doctor, DoctorPersoClass)


class SpecialityPersoClass(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
    ordering = ('name',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ("Spécialité", {"fields": ("name",)}),
        ("Suivi", {"fields": ("created_at", "updated_at")}),
    )
admin.site.register(Speciality, SpecialityPersoClass)


class PatientPersoClass(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date', 'is_active')
    list_filter = ('is_active', 'birth_date')
    search_fields = ('last_name', 'first_name', 'national_id')
    ordering = ('last_name',)
    readonly_fields = ('created_at', 'updated_at')
    actions = [activate_accounts, deactivate_accounts]
    inlines = [AppointmentStacked]
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email", "is_active")}),
        ("Patient", {"fields": ("national_id", "phone", "birth_date")}),
        ("Suivi", {"fields": ("created_at", "updated_at")}),
    )
admin.site.register(Patient, PatientPersoClass)