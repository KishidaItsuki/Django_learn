from django.contrib import admin

from .models import Author

class AuthorAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "username", "is_staff", "is_active")

admin.site.register(Author, AuthorAdmin)