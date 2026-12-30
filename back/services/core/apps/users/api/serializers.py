from rest_framework import serializers
from ..models.user import User


class UserSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        required=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = [
            "id",
            "name",
            "last_name",
            "apodo",
            "birth_date",
            "budget",
            "email",
            "password",
            "phone_number",
            "is_active",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "budget",
            "is_active",
            "created_at",
            "updated_at",
        ]

    def create(self, validated_data):
        """Crea un nuevo usuario utilizando el modelo User y no el por defecto de Django"""
        return User.objects.create_user(**validated_data)
    
    def update(self, instance, validated_data):
        """actualiza la información de un usuario"""
        for attr, value in validated_data.items():
            if attr == "password":
                instance.set_password(value)
            else:
                setattr(instance, attr, value)
        instance.save()
        return instance