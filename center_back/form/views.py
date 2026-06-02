from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from form.client_serializer import ClientSerializer
from .models import Client

@api_view(['POST']) 
def create_client (request): 
  serializer = ClientSerializer(data=request.data)
  if serializer.is_valid() :
    client = serializer.save()
    clientresponse = ClientSerializer(client)
    return Response( clientresponse.data ,status=201)
  else :
    return Response("data is not valide",status=404)
  
@api_view(['GET'])
def get_clients(request):
    clients = Client.objects.all()
    serializer = ClientSerializer(clients, many=True)
    return Response(serializer.data,status=200)