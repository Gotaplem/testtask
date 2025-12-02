from rest_framework import serializers
from .models import User, Event, EventRegistration

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'name', 'age']


class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = '__all__'


class EventRegistrationSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(read_only=True)
    event = serializers.PrimaryKeyRelatedField(read_only=True)
    user_info = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = EventRegistration
        fields = ['id', 'user', 'user_info', 'event', 'registered_at']

    def get_user_info(self, obj):
        return {
            'id': obj.user.id,
            'username': obj.user.username,
            'email': obj.user.email,
            'name': getattr(obj.user, 'name', None),
        }