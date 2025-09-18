from rest_framework import serializers
from .models import User

class CreateUserSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)

    class Meta:
        model=User
        fields=['username','email','password','role','first_name','last_name']

    def validate_role(self,value):
        if value not in ['teacher','parent']:
            raise serializers.ValidationError("Role must be teacher or parent.")
        return value
    
    def create(self,validate_data):
        password=validate_data.pop('password')
        user=User(**validate_data)
        user.set_password(password)
        user.save()
        return user