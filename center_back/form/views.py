from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from form.client_serializer import ClientSerializer

@api_view(['POST']) 
def create_client (request): 
  serializer = ClientSerializer(data=request.data)
  if serializer.is_valid() :
    client = serializer.save()
    clientresponse = ClientSerializer(client)
    return Response( clientresponse.data ,status=201)
  else :
    return Response("data is not valide",status=404)