from django.contrib.auth.models import Group
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from encyclopedia.models import Person, Era
from gallery.models import Work, Category

UserModel = get_user_model()


class GalleryModelTest(TestCase):
    def setUp(self):
        self.user = UserModel.objects.create_user(
            username='author2',
            email='b@b.com',
            password='pass',
        )
        self.era = Era.objects.create(
            name='Modern',
            start_year=1900,
            end_year=2000,
            description='Desc',
            created_by=self.user,
        )
        self.person = Person.objects.create(
            first_name='Pablo',
            last_name='Picasso',
            birth_year=1881,
            nationality='Spanish',
            short_bio='Bio',
            biography='Bio',
            era=self.era,
            created_by=self.user,
        )
        self.category = Category.objects.create(
            name='Painting',
            description='Art',
            created_by=self.user,
        )


    def test_word_slug_and_m2m(self):
        work = Work.objects.create(
            title='Guernica',
            person=self.person,
            description='Painting',
            created_by=self.user,
        )
        work.categories.add(self.category)
        self.assertEqual(work.slug, 'guernica')
        self.assertIn(self.category, work.categories.all())



class PersonViewTest(TestCase):
    def setUp(self) -> None:
        self.user = UserModel.objects.create_user(
            username='viewer',
            email='v@v.com',
            password='pass',
        )
        self.editor_group = Group.objects.get_or_create(
            name='Editors'
        )
        self.person = Person.objects.create(
            first_name='Test',
            last_name='Person',
            birth_year=1900,
            nationality='Test',
            short_bio='Bio',
            biography='Bio',
            created_by=self.user,
        )


    def test_person_list_view(self):
        response = self.client.get(reverse('encyclopedia:people'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test')


    def test_person_detail_view(self):
        response = self.client.get(reverse('encyclopedia:detail', kwargs={'slug': self.person.slug}))
        self.assertEqual(response.status_code, 200)


    def test_edit_requires_login(self):
        response = self.client.get(reverse('encyclopedia:edit', kwargs={'slug': self.person.slug}))
        self.assertEqual(response.status_code, 302)


    def test_edit_by_owner(self):
        self.client.login(
            username='viewer',
            password = 'pass',
        )
        response = self.client.get(reverse('encyclopedia:edit', kwargs={'slug': self.person.slug}))
        self.assertEqual(response.status_code, 200)


    def test_edit_by_non_owner_forbidden(self):
        other_user = UserModel.objects.create_user(
            username='other',
            email='o@o.com',
            password='pass',
        )
        self.client.login(username='other', password='pass')
        response = self.client.get(reverse('encyclopedia:edit', kwargs={'slug': self.person.slug}))
        self.assertEqual(response.status_code, 403)