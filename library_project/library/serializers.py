from rest_framework import serializers
from .models import Author,Book, Borrower, BorrowRecord
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email','password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User(
            username = validated_data['username'],
            email = validated_data.get('email', '')
        )
        user.set_password(validated_data['password'])
        user.save()
        return user

class BorrowerSerilaizer(serializers.ModelSerializer):
    user = UserSerializer()
    
    class Meta:
        model = Borrower
        filed = ['id','user','phone_number', 'address']
        
        
    def create(self, validated_data):
        user_data = validated_data.pop('user')
        user = UserSerializer.create(UserSerializer(), validated_data=user_data)
        borrower = Borrower.objects.create(user=user, **validated_data)
        return borrower




class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'
        
        
class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'
        

class BorrowerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Borrower
        fields = '__all__'

class BorrowRecordSerializer(serializers.ModelSerializer):
    
    fine = serializers.SerializerMethodField() #custom field
    class Meta:
        model = BorrowRecord
        fields = '__all__'
        
    def create(self, validated_data):
        validated_data['borrower'] = self.context['request'].user.borrower
        return super().create(validated_data)
        
    def get_fine(self, obj):
        if obj.returned and obj.return_date > obj.due_date:
            days_late  = (obj.return_date - obj.due_date).days
            return days_late * 1
        return 0