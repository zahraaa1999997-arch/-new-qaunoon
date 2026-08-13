from rest_framework import serializers
from .models import Plan, Subscription

class PlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plan
        fields = ['id', 'title', 'description', 'price', 'duration_days']

class SubscriptionSerializer(serializers.ModelSerializer):
    plan_title = serializers.CharField(source='plan.title', read_only=True)

    class Meta:
        model = Subscription
        fields = ['id', 'plan', 'plan_title', 'start_date', 'end_date', 'is_active']
