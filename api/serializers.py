from rest_framework import serializers
from encyclopedia.models import Person, Era, Quote, Influence
from gallery.models import Work, Category


class QuoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quote
        fields = ['id', 'text', 'source']


class PersonSerializer(serializers.ModelSerializer):
    quotes = QuoteSerializer(many=True, read_only=True)

    class Meta:
        model = Person
        fields = ['id', 'first_name', 'last_name', 'birth_year', 'nationality', 'slug', 'short_bio', 'quotes']


class EraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Era
        fields = ['id', 'name', 'start_year', 'end_year', 'color_hex']




class InfluenceSerializer(serializers.ModelSerializer):
    influencer_name = serializers.StringRelatedField(source='influencer', read_only=True)
    influenced_name = serializers.StringRelatedField(source='influenced', read_only=True)

    class Meta:
        model = Influence
        fields = ['id', 'influencer', 'influencer_name', 'influenced', 'influenced_name' , 'description']


class WorkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Work
        fields = ['id', 'title', 'person', 'year_created', 'is_masterpiece', 'slug']


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description']