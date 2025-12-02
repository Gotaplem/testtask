from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import User, Event, EventRegistration
from .serializer import UserSerializer, EventSerializer, EventRegistrationSerializer
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from rest_framework.authentication import SessionAuthentication, TokenAuthentication

@api_view (['GET'])
def get_users (request):
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def create_user(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        
        user.set_password(request.data['password'])
        
        user.save()
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view (['GET', 'PUT', 'DELETE'])
def user_detail(request, pk):
    try:
        user = User.objects.get(pk=pk)
    except User.DoesNotExist:
        return Response({'error':'User not found'}, status=404)

    if request.method == 'GET':
        serializer = UserSerializer(user)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer= UserSerializer(user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

@api_view (['GET', 'POST'])
def login(request):
    if request.method == 'GET':
        return Response({'message': 'Send POST with username and password'})
    
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username,password=password)
    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response({'token':token.key})
    else:
        return Response({'error':'Invalid username or passwird'}, status=status.HTTP_400_BAD_REQUEST)


@api_view (['GET'])
def event_list (request):
    events = Event.objects.all()
    serializer = EventSerializer(events, many=True)
    return Response(serializer.data)
        

@api_view (['POST'])
def create_event (request):
    serializer = EventSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view (['GET', 'PUT', 'DELETE'])
def event_detail(request, pk):
    try:
        event = Event.objects.get(pk=pk)
    except Event.DoesNotExist:
        return Response({'error': 'User not found'}, status=404)

    if request.method == 'GET':
        serializer = EventSerializer(event)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = EventSerializer(event, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':
        event.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    


@api_view(['POST', 'DELETE'])
@permission_classes([IsAuthenticated])
def register_event(request, pk):
    """
    POST  /api/events/<pk>/register/   -> зарегистрировать текущего пользователя на событие
    DELETE /api/events/<pk>/register/   -> отписаться текущего пользователя от события
    """
    try:
        event = Event.objects.get(pk=pk)
    except Event.DoesNotExist:
        return Response({'error': 'Event not found'}, status=status.HTTP_404_NOT_FOUND)

    user = request.user

    if request.method == 'POST':
        registration, created = EventRegistration.objects.get_or_create(user=user, event=event)
        if not created:
            return Response({'detail': 'Already registered'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = EventRegistrationSerializer(registration)
        # TODO: тут можно запустить отправку email (bonus) через сигнал или celery
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    try:
        registration = EventRegistration.objects.get(user=user, event=event)
    except EventRegistration.DoesNotExist:
        return Response({'detail': 'Registration not found'}, status=status.HTTP_404_NOT_FOUND)
    registration.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def event_registrations_list(request, pk):
    try:
        event = Event.objects.get(pk=pk)
    except Event.DoesNotExist:
        return Response({'error': 'Event not found'}, status=status.HTTP_404_NOT_FOUND)

    if not (request.user == event.organizer or request.user.is_staff):
        return Response({'detail': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)

    regs = EventRegistration.objects.filter(event=event).select_related('user')
    serializer = EventRegistrationSerializer(regs, many=True)
    return Response(serializer.data)

@login_required
def register_event_form(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        EventRegistration.objects.create(user=request.user, event=event)
        return redirect('event_list') 
    return render(request, 'events/register_event.html', {'event': event})


def register_user_to_event(user, event):
    registration, created = EventRegistration.objects.get_or_create(user=user, event=event)
    return registration, created

@login_required
def register_event_form(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        registration, created = register_user_to_event(request.user, event)
        if created:
            message = "You have successfully registered."
        else:
            message = "You are already registered."
        return render(request, 'events/register_event.html', {'event': event, 'message': message})
    return render(request, 'events/register_event.html', {'event': event})
    

@api_view(['POST', 'DELETE'])
@authentication_classes([TokenAuthentication, SessionAuthentication])
@permission_classes([IsAuthenticated])
def register_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    user = request.user

    if request.method == 'POST':
        registration, created = register_user_to_event(user, event)
        if not created:
            return Response({'detail': 'Already registered'}, status=400)
        serializer = EventRegistrationSerializer(registration)
        return Response(serializer.data, status=201)

    try:
        registration = EventRegistration.objects.get(user=user, event=event)
    except EventRegistration.DoesNotExist:
        return Response({'detail': 'Registration not found'}, status=404)
    registration.delete()
    return Response(status=204)