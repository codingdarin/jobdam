from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """
    기본 사용자 정보 시리얼라이저
    """
    age = serializers.ReadOnlyField()
    target_tags = serializers.ReadOnlyField()
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email',
            'birth_year', 'age', 'region', 'education',
            'is_neet', 'is_disabled', 'is_low_income', 'is_career_break',
            'interests', 'bio', 'target_tags',
            'experience', 'hammer_level', 'is_employed',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'experience', 'hammer_level', 'created_at', 'updated_at']


class SignUpSerializer(serializers.ModelSerializer):
    """
    회원가입 시리얼라이저
    """
    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password],
        style={'input_type': 'password'}
    )
    password2 = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
        label='비밀번호 확인'
    )
    
    class Meta:
        model = User
        fields = [
            'username', 'email', 'password', 'password2',
            'birth_year', 'region', 'education',
            'is_neet', 'is_disabled', 'is_low_income', 'is_career_break',
            'interests', 'bio'
        ]
    
    def validate(self, attrs):
        """
        비밀번호 일치 검증
        """
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({
                "password": "비밀번호가 일치하지 않습니다."
            })
        return attrs
    
    def validate_email(self, value):
        """
        이메일 중복 검증
        """
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("이미 사용 중인 이메일입니다.")
        return value
    
    def create(self, validated_data):
        """
        사용자 생성
        """
        # password2는 검증용이므로 제거
        validated_data.pop('password2')
        
        # 사용자 생성 (비밀번호 암호화 처리)
        user = User.objects.create_user(**validated_data)
        
        # 가입 보너스 경험치 지급
        user.add_experience(10)
        
        return user


class LoginSerializer(serializers.Serializer):
    """
    로그인 시리얼라이저
    """
    username = serializers.CharField(required=True)
    password = serializers.CharField(
        required=True,
        write_only=True,
        style={'input_type': 'password'}
    )


class ProfileSerializer(serializers.ModelSerializer):
    """
    프로필 조회/수정 시리얼라이저
    """
    age = serializers.ReadOnlyField()
    target_tags = serializers.ReadOnlyField()

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email',
            'birth_year', 'age', 'region', 'education',
            'is_neet', 'is_disabled', 'is_low_income', 'is_career_break',
            'interests', 'bio', 'target_tags',
            'experience', 'hammer_level', 'is_employed',
            'onboarding_completed',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'username', 'email',
            'experience', 'hammer_level',
            'onboarding_completed',
            'created_at', 'updated_at'
        ]
    
    def update(self, instance, validated_data):
        """
        프로필 업데이트 시 경험치 지급
        """
        # 기본 업데이트
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        # 프로필 업데이트 경험치
        instance.add_experience(5)
        
        return instance


class EmploymentSerializer(serializers.ModelSerializer):
    """
    취업 성공 처리 시리얼라이저
    """
    class Meta:
        model = User
        fields = ['is_employed']
    
    def update(self, instance, validated_data):
        """
        취업 성공 처리 - 벽을 부수는 순간!
        """
        if validated_data.get('is_employed') and not instance.is_employed:
            instance.is_employed = True
            instance.add_experience(100)  # 취업 성공 보너스 경험치
            instance.save()
        
        return instance