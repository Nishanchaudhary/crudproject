from django.contrib import admin
from .models import User
from .models import Student,Instructor, Course, Enrollment, Attendance
from django.contrib.auth.admin import UserAdmin
# Register your models here.

class CustomUserAdmin(UserAdmin):
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('role',)}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'role', 'password1', 'password2'),
        }),
    )
    list_display = ('username', 'age', 'email', 'role', 'address', 'is_staff')
    search_fields = ('email',)
    ordering = ('email',)

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'email', 'phone_number', 'created_at', 'updated_at')
    search_fields = ('name', 'email')

class InstructorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone_number', 'expertise', 'created_at', 'updated_at')
    search_fields = ('name', 'email')   

class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'enrollment_date')
    search_fields = ('student__name', 'course__title')
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'created_at', 'updated_at')
    search_fields = ('title',)

class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'date', 'status')
    search_fields = ('student__name', 'date')

admin.site.register(Student, StudentAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(Enrollment, EnrollmentAdmin)
admin.site.register(Attendance, AttendanceAdmin)
admin.site.register(Instructor, InstructorAdmin)
admin.site.register(User)