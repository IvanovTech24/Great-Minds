from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from encyclopedia.models import Person


UserModel = get_user_model()


class APITestCase(TestCase):
    def setUp(self) -> None:
        self.client = APIClient()
        self.user = UserModel.objects.create_user(
            username='apiuser',
            email='api@api.com',
            password='pass',
        )
        self.person = Person.objects.create(
            first_name='API',
            last_name='Test',
            birth_year=2000,
            nationality='Test',
            short_bio='Bio',
            biography='Bio',
            created_by=self.user,
        )


    def test_api_list_people_anonymous(self):
        response = self.client.get(reverse('person-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)


    def test_api_create_person_authenticated(self):
        self.client.force_authenticate(user=self.user)
        data = {
            'first_name': 'New',
            'last_name': 'Person',
            'birth_year': 1990,
            'nationality': 'Test',
            'short_bio': 'Bio',
            'biography': 'Bio',
        }
        response = self.client.post(reverse('person-list'), data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


    def test_api_create_person_unauthenticated(self):
        data = {
            'first_name': 'Fail',
            'last_name': 'Person',
        }
        response = self.client.post(reverse('person-list'), data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

