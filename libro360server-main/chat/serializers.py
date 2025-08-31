from rest_framework import serializers
from .models import *

class ChatbotDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatbotData
        fields = ['response']

class userSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields=['Emp_ID','name','role','password','mobile']

    
class OsInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserOsInfo
        fields=['user.id','info']

class ChatMessageSerializer(serializers.ModelSerializer):
    timestamp = serializers.SerializerMethodField()
    class Meta:
        model = ChatMessage
        fields = ['sender_id', 'receiver_id', 'msg_data', 'timestamp']
        read_only_fields = ['timestamp']

    def get_timestamp(self, obj):
        # Format the timestamp to only include date and time
        return obj.timestamp.strftime("%Y-%m-%d %H:%M:%S") 