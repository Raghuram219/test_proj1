from rest_framework import viewsets
from app.models import *
from app.serializers import *
from rest_framework.permissions import IsAuthenticated,AllowAny

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

    # actions = {
    #     'CREATE':StudenttCreate
    # }
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudenttCreate
    permission_classes = [IsAuthenticated]

    actions = {
        'CREATE':StudenttCreate,
        'RETRIEVE':StudentSerializer,
        'LIST':StudentSerializer,
    }

    def get_serializer_class(self):
        return self.actions.get(self.action, StudentSerializer)

