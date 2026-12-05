from django.test import TestCase
from django.contrib.auth import get_user_model


UserModel = get_user_model()


class CustomUserModelTest(TestCase):
    def test_create_user_with_email(self):
        user = UserModel.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpassword123'
        )
        self.assertEqual(user.email, 'test@example.com')
        self.assertTrue(user.check_password('testpassword123'))
        self.assertTrue(hasattr(user, 'profile'))


    def test_profile_slug_auto_generated(self):
        user = UserModel.objects.create_user(
            username='testuser2',
            email='test2@example.com',
            password='testpassword123',
        )
        self.assertEqual(user.profile.slug, 'testuser2')
