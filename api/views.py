from django.shortcuts import render
from rest_framework import viewsets
from rest_framework import status
from .models import *
from .serializers import *
from rest_framework import generics, permissions
from rest_framework.response import Response
from .serializers import UserRegistrationSerializer
from .permissions import IsInstructor, IsStudent, IsSuperuser, IsAdmin
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]

# Create your views here.
class StudentViewSet(viewsets.ViewSet):
    # permission_classes = [IsStudent,IsSuperuser,IsAdmin]

    def list(self,request, *args, **kwargs):
        students = Student.objects.all()
        serializer = StudentSerializer(students,many=True)
        return Response(serializer.data)
    def retrieve(self,request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            student = Student.objects.get(id=id)
            serializer = StudentSerializer(student)
            return Response(serializer.data)
        return Response({"message": "Student not found"}, status=status.HTTP_404_NOT_FOUND)
    def create(self, request):
        serializer = StudentSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def update(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            student = Student.objects.get(id=id)
            serializer = StudentSerializer(student, data = request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": "Student not found"}, status=status.HTTP_404_NOT_FOUND)
    
    def destroy(self, request, pk=None,*args, **kwargs):
        id = pk
        if id is not None:
            student = Student.objects.get(id=id)
            student.delete()
            return Response({"message": "student deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        return Response({"message": "Student not found"}, status=status.HTTP_404_NOT_FOUND)

class CourseViewSet(viewsets.ViewSet):
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['price', 'instructor']
    search_fields = ['title', 'description']
    queryset = Course.objects.all()

    # permission_classes = [IsInstructor, IsSuperuser, IsAdmin]
    def list(self, request,*args, **kwargs):
        # Example: Version-specific logic
        if request.version == 'v1':
            # Legacy behavior
            queryset = self.queryset.filter(active=True)
        else:
            # New behavior for v2+
            queryset = self.queryset.all()

        # Apply filtering manually
        for backend in self.filter_backends:
            queryset = backend().filter_queryset(request, queryset, self)
        # Pagination
        paginator = PageNumberPagination()
        paginator.page_size = 10
        page = paginator.paginate_queryset(queryset, request)
        
        if page is not None:
            serializer = CourseSerializer(page, many=True)
            return paginator.get_paginated_response(serializer.data)
        
        serializer = CourseSerializer(queryset, many=True)
        return Response({
            'version': request.version,
            'data': serializer.data
        })
        
    def retrieve(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            course = Course.objects.get(id=id)
            serializer = CourseSerializer(course)
            return Response(serializer.data)
        return Response({"message": "Course not found"}, status=status.HTTP_404_NOT_FOUND)

    def create(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            course = Course.objects.get(id=id)
            serializer = CourseSerializer(course, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": "Course not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            course = Course.objects.get(id=id)
            course.delete()
            return Response({"message": "Course deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        return Response({"message": "Course not found"}, status=status.HTTP_404_NOT_FOUND)

class InstructorViewSet(viewsets.ViewSet):
    permission_classes = [IsInstructor,IsSuperuser,IsAdmin]

    def list(self, request, *args, **kwargs):
        instructors = Instructor.objects.all()
        serializer = InstructorSerializer(instructors, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            instructor = Instructor.objects.get(id=id)
            serializer = InstructorSerializer(instructor)
            return Response(serializer.data)
        return Response({"message": "Instructor not found"}, status=status.HTTP_404_NOT_FOUND)

    def create(self, request):
        serializer = InstructorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            instructor = Instructor.objects.get(id=id)
            serializer = InstructorSerializer(instructor, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": "Instructor not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            instructor = Instructor.objects.get(id=id)
            instructor.delete()
            return Response({"message": "Instructor deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        return Response({"message": "Instructor not found"}, status=status.HTTP_404_NOT_FOUND)

class EnrollmentViewSet(viewsets.ViewSet):

    def list(self, request, *args, **kwargs):
        enrollments = Enrollment.objects.all()
        serializer = EnrollmentSerializer(enrollments, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            enrollment = Enrollment.objects.get(id=id)
            serializer = EnrollmentSerializer(enrollment)
            return Response(serializer.data)
        return Response({"message": "Enrollment not found"}, status=status.HTTP_404_NOT_FOUND)

    def create(self, request):
        serializer = EnrollmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            enrollment = Enrollment.objects.get(id=id)
            serializer = EnrollmentSerializer(enrollment, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": "Enrollment not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            enrollment = Enrollment.objects.get(id=id)
            enrollment.delete()
            return Response({"message": "Enrollment deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        return Response({"message": "Enrollment not found"}, status=status.HTTP_404_NOT_FOUND)

class AttendanceViewSet(viewsets.ViewSet):

    def list(self, request, *args, **kwargs):
        attendances = Attendance.objects.all()
        serializer = AttendanceSerializer(attendances, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            attendance = Attendance.objects.get(id=id)
            serializer = AttendanceSerializer(attendance)
            return Response(serializer.data)
        return Response({"message": "Attendance not found"}, status=status.HTTP_404_NOT_FOUND)

    def create(self, request):
        serializer = AttendanceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            attendance = Attendance.objects.get(id=id)
            serializer = AttendanceSerializer(attendance, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"message": "Attendance not found"}, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, pk=None, *args, **kwargs):
        id = pk
        if id is not None:
            attendance = Attendance.objects.get(id=id)
            attendance.delete()
            return Response({"message": "Attendance deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        return Response({"message": "Attendance not found"}, status=status.HTTP_404_NOT_FOUND)