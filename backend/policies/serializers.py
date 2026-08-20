from rest_framework import serializers
from django.db.models import Avg
from .models import Policy, Review, Bookmark, ReviewLike, JobSupportCenter, Job, JobBookmark


class PolicyListSerializer(serializers.ModelSerializer):
    """
    정책 목록 시리얼라이저 (간단한 정보)
    """
    status = serializers.ReadOnlyField()
    days_remaining = serializers.ReadOnlyField()

    class Meta:
        model = Policy
        fields = [
            'id', 'title', 'organization',
            'policy_type', 'category', 'region',
            'age_min', 'age_max', 'education',
            'application_start', 'application_end',
            'status', 'days_remaining',
            'view_count', 'created_at'
        ]


class ReviewSerializer(serializers.ModelSerializer):
    """
    후기 시리얼라이저
    """
    user = serializers.SerializerMethodField()
    is_author = serializers.SerializerMethodField()
    like_count = serializers.IntegerField(read_only=True, default=0)
    is_liked = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = [
            'id', 'policy', 'user', 'rating', 'content',
            'is_author', 'like_count', 'is_liked',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'policy', 'user', 'created_at', 'updated_at']

    def get_user(self, obj):
        """작성자 정보"""
        return {
            'id': obj.user.id,
            'username': obj.user.username,
            'hammer_level': obj.user.hammer_level
        }

    def get_is_author(self, obj):
        """작성자 본인 확인"""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.user == request.user
        return False

    def get_is_liked(self, obj):
        """도움이 돼요 눌렀는지 확인"""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return ReviewLike.objects.filter(
                user=request.user,
                review=obj
            ).exists()
        return False

    def validate_rating(self, value):
        """평점 범위 검증"""
        if not 1 <= value <= 5:
            raise serializers.ValidationError("평점은 1-5 사이여야 합니다.")
        return value


    def create(self, validated_data):
        """후기 작성 시 경험치 지급"""
        review = super().create(validated_data)
        review.user.add_experience(10)  # 후기 작성 경험치
        return review



class PolicyDetailSerializer(serializers.ModelSerializer):
    """
    정책 상세 시리얼라이저
    """
    status = serializers.ReadOnlyField()
    days_remaining = serializers.ReadOnlyField()
    is_bookmarked = serializers.SerializerMethodField()
    review_count = serializers.SerializerMethodField()
    average_rating = serializers.SerializerMethodField()
    reviews = serializers.SerializerMethodField()

    class Meta:
        model = Policy
        fields = [
            'id', 'title', 'content', 'organization',
            'policy_type', 'category', 'region',
            'age_min', 'age_max', 'education', 'career', 'salary',
            'support_detail', 'recruitment_count',
            'application_start', 'application_end',
            'target_tags', 'source_url', 'api_source',
            'view_count', 'status', 'days_remaining',
            'is_bookmarked', 'review_count', 'average_rating',
            'reviews',
            'created_at', 'updated_at'
        ]

    def get_is_bookmarked(self, obj):
        """북마크 여부 확인"""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Bookmark.objects.filter(
                user=request.user,
                policy=obj
            ).exists()
        return False

    def get_review_count(self, obj):
        """후기 개수"""
        return obj.reviews.count()

    def get_average_rating(self, obj):
        """평균 평점"""
        avg = obj.reviews.aggregate(Avg('rating'))['rating__avg']
        return round(avg, 1) if avg else None

    def get_reviews(self, obj):
        """후기 목록 (좋아요 개수 포함)"""
        from django.db.models import Count
        reviews = obj.reviews.annotate(like_count=Count('likes'))
        return ReviewSerializer(
            reviews,
            many=True,
            context=self.context
        ).data


class BookmarkSerializer(serializers.ModelSerializer):
    """
    북마크 시리얼라이저
    """
    policy = PolicyListSerializer(read_only=True)
    policy_id = serializers.PrimaryKeyRelatedField(
        queryset=Policy.objects.all(),
        source='policy',
        write_only=True
    )

    class Meta:
        model = Bookmark
        fields = ['id', 'policy', 'policy_id', 'created_at']
        read_only_fields = ['id', 'created_at']

    def create(self, validated_data):
        """북마크 추가 시 경험치 지급"""
        bookmark = super().create(validated_data)
        bookmark.user.add_experience(2)  # 북마크 경험치
        return bookmark


class RecommendPolicySerializer(serializers.ModelSerializer):
    """
    추천 정책 시리얼라이저
    """
    status = serializers.ReadOnlyField()
    days_remaining = serializers.ReadOnlyField()
    reason = serializers.CharField(read_only=True)  # 추천 이유
    
    class Meta:
        model = Policy
        fields = [
            'id', 'title', 'organization',
            'policy_type', 'category', 'region',
            'age_min', 'age_max', 'target_tags',
            'application_end', 'status', 'days_remaining',
            'reason'
        ]


class JobSupportCenterSerializer(serializers.ModelSerializer):
    """
    취업지원기관 시리얼라이저
    """
    distance = serializers.SerializerMethodField()  # 거리 (미터)
    
    class Meta:
        model = JobSupportCenter
        fields = [
            'id', 'name', 'address',
            'latitude', 'longitude',
            'phone', 'description',
            'distance'
        ]
        read_only_fields = ['id']
    
    def get_distance(self, obj):
        """
        요청한 좌표와의 거리 계산 (Haversine formula)
        context에 'user_lat', 'user_lng'가 있어야 함
        """
        user_lat = self.context.get('user_lat')
        user_lng = self.context.get('user_lng')
        
        if not user_lat or not user_lng:
            return None
        
        from math import radians, sin, cos, sqrt, atan2
        
        # Haversine formula
        R = 6371000  # 지구 반지름 (미터)
        
        lat1 = radians(float(user_lat))
        lon1 = radians(float(user_lng))
        lat2 = radians(float(obj.latitude))
        lon2 = radians(float(obj.longitude))
        
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1-a))
        
        distance = R * c
        return round(distance, 2)  # 미터 단위, 소수점 2자리


class JobListSerializer(serializers.ModelSerializer):
    """
    채용공고 목록 시리얼라이저
    """
    class Meta:
        model = Job
        fields = [
            'id', 'company_name', 'job_title',
            'employment_type', 'entry_type',
            'required_career', 'required_education',
            'salary', 'salary_type',
            'address', 'recruitment_period',
            'posted_date', 'view_count'
        ]


class JobDetailSerializer(serializers.ModelSerializer):
    """
    채용공고 상세 시리얼라이저
    """
    class Meta:
        model = Job
        fields = [
            'id', 'company_name', 'job_title',
            'employment_type', 'entry_type',
            'required_career', 'required_education',
            'salary', 'salary_type',
            'contact', 'address',
            'recruitment_period',
            'registration_agency',
            'posted_date', 'registered_date',
            'view_count',
            'created_at', 'updated_at'
        ]


class JobBookmarkSerializer(serializers.ModelSerializer):
    """
    채용공고 북마크 시리얼라이저
    """
    job = JobListSerializer(read_only=True)
    job_id = serializers.PrimaryKeyRelatedField(
        queryset=Job.objects.all(),
        source='job',
        write_only=True
    )

    class Meta:
        model = JobBookmark
        fields = ['id', 'job', 'job_id', 'created_at']
        read_only_fields = ['id', 'created_at']

    def create(self, validated_data):
        """북마크 추가 시 경험치 지급"""
        bookmark = super().create(validated_data)
        bookmark.user.add_experience(2)  # 북마크 경험치
        return bookmark
