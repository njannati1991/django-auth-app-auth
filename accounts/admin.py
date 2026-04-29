from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, UserAvatar



class UserAvatarInline(admin.TabularInline):
    model = UserAvatar
    extra = 1
    max_num = 1
    can_delete = True

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):

    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('mobile', 'birth_date', 'national_code', 'address', 'mobile_verified')}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('mobile', 'birth_date', 'national_code', 'address', 'mobile_verified')}),
    )

    list_display = ('id', 'username', 'email', 'first_name', 'last_name', 'mobile', 'mobile_verified')
    list_display_links = ('id', 'username', 'first_name', 'last_name')
    list_filter = ('mobile_verified', 'is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'email', 'mobile')
    ordering = ('username',)

    inlines = [UserAvatarInline]
    
    