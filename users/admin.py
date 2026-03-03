from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User

    fieldsets = UserAdmin.fieldsets + (
        ("Додаткова інформація", {
            "fields": (
                "phone",
                "delivery_address",
                "price_category",
            )
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Додаткова інформація", {
            "fields": (
                "phone",
                "delivery_address",
                "price_category",
            )
        }),
    )

    list_display = (
        "username",
        "email",
        "phone",
        "price_category",
        "is_staff",
    )