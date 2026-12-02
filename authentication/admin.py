from django.contrib import admin

# Register your models here.

from django.contrib import admin

from django.contrib.auth.admin import UserAdmin

from .models import Profile


@admin.register(Profile)

class ProfileAdmin(UserAdmin):

    fieldsets = UserAdmin.fieldsets + (

        ('Additional Information', {'fields': ('phone',)}),

    )

    add_fieldsets = UserAdmin.add_fieldsets + (

        ('Additional Information', {'fields': ('phone',)}),
        
    )
