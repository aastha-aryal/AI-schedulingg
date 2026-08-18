from rest_framework import viewsets

from .models import (
    Teacher,
    Course,
    Room,
    TimeSlot,
    Schedule,
    LeaveRequest,
    Substitution
)

from .serializers import (
    TeacherSerializer,
    CourseSerializer,
    RoomSerializer,
    TimeSlotSerializer,
    ScheduleSerializer,
    LeaveRequestSerializer,
    SubstitutionSerializer
)


class TeacherViewSet(viewsets.ModelViewSet):

    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer


class CourseViewSet(viewsets.ModelViewSet):

    queryset = Course.objects.all()
    serializer_class = CourseSerializer


class RoomViewSet(viewsets.ModelViewSet):

    queryset = Room.objects.all()
    serializer_class = RoomSerializer


class TimeSlotViewSet(viewsets.ModelViewSet):

    queryset = TimeSlot.objects.all()
    serializer_class = TimeSlotSerializer


class ScheduleViewSet(viewsets.ModelViewSet):

    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer


class LeaveRequestViewSet(viewsets.ModelViewSet):

    queryset = LeaveRequest.objects.all()
    serializer_class = LeaveRequestSerializer


class SubstitutionViewSet(viewsets.ModelViewSet):

    queryset = Substitution.objects.all()
    serializer_class = SubstitutionSerializer