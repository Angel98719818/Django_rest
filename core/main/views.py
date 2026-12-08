from rest_framework import viewsets
from .models import Mymodel
from .serializers import MymodelSerializer


class MyModelViewSet(viewsets.ModelViewSet):
    queryset = Mymodel.objects.all()
    serializer_class = MymodelSerializer