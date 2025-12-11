from django.contrib import admin
from django import forms
from .models import Userinfo, Category, Contactus, ComplaintRegister
from django.db import models



# ✅ Custom widget for admin_note
class AdminNoteWidget(forms.Textarea):
    def __init__(self, *args, **kwargs):
        super().__init__(attrs={'rows': 4, 'cols': 60}, *args, **kwargs)


# ✅ User Management
@admin.register(Userinfo)
class UserinfoAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'contact', 'status', 'created_at')
    list_editable = ('status',)
    list_filter = ('status',)
    search_fields = ('name', 'email', 'contact')
    ordering = ('id',)
    list_per_page = 10
    readonly_fields = ('created_at', 'updated_at')


# ✅ Category Management
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'cname', 'created_at')
    search_fields = ('cname',)
    ordering = ('id',)
    list_per_page = 10
    readonly_fields = ('created_at',)


# ✅ Contact Messages
@admin.register(Contactus)
class ContactusAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'phone', 'status', 'created_at')
    list_editable = ('status',)
    search_fields = ('name', 'email', 'phone')
    list_filter = ('status',)
    ordering = ('id',)
    list_per_page = 10
    readonly_fields = ('created_at', 'updated_at')


# ✅ Complaint Management
@admin.register(ComplaintRegister)
class ComplaintRegisterAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_email', 'category_name', 'status', 'admin_note', 'created_at')
    list_editable = ('status','admin_note')
    list_filter = ('status', 'category')
    search_fields = ('message', 'user__email', 'category__cname')
    ordering = ('id',)
    list_per_page = 10
    readonly_fields = ('created_at', 'updated_at')

    formfield_overrides = {
        models.TextField: {'widget': AdminNoteWidget},
    }

    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = "User Email"

    def category_name(self, obj):
        return obj.category.cname
    category_name.short_description = "Category"




