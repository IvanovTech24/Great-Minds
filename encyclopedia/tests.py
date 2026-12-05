from django.test import TestCase
from django.db.utils import IntegrityError
from django.contrib.auth import get_user_model
from encyclopedia.models import Person, Quote, Era, Influence
from encyclopedia.forms import PersonForm, InfluenceForm


UserModel = get_user_model()


class EncyclopediaModelTest(TestCase):
    def setUp(self):
        self.user = UserModel.objects.create_user(
            username='author',
            email='a@a.com',
            password='pass',
        )
        self.era = Era.objects.create(
            name='Renaissance',
            start_year=1400,
            end_year=1600,
            description='Desc',
            created_by=self.user,
        )
        self.person = Person.objects.create(
            first_name='Leonardo',
            last_name='da Vinci',
            birth_year=1452,
            nationality='Italian',
            short_bio='Bio',
            biography='Full bio',
            era=self.era,
            created_by=self.user,
        )


    def test_person_slug_auto_generated(self):
        self.assertEqual(self.person.slug, 'leonardo-da-vinci')


    def test_person_str_method(self):
        self.assertEqual(str(self.person), 'Leonardo da Vinci')


    def test_quote_creation(self):
        quote = Quote.objects.create(
            text='Simplicity is the ultimate sophistication.',
            person=self.person,
            created_by=self.user,
        )
        self.assertEqual(quote.person, self.person)
        self.assertIn('Simplicity', str(quote))


class InfluenceModelTest(TestCase):
    def setUp(self) -> None:
        self.person1 = Person.objects.create(
            first_name='A',
            last_name='B',
            birth_year=1900,
            nationality='X',
            short_bio='Bio',
            biography='Bio',
        )
        self.person2 = Person.objects.create(
            first_name='C',
            last_name='D',
            birth_year=1901,
            nationality='X',
            short_bio='Bio',
            biography='Bio',
        )


    def test_influence_unique_constraint(self):
        Influence.objects.create(
            influencer=self.person1,
            influenced=self.person2,
        )
        with self.assertRaises(IntegrityError):
            Influence.objects.create(
                influencer=self.person1,
                influenced=self.person2,
            )



class PersonFormTest(TestCase):
    def test_valid_form(self):
        form_data = {
            'first_name': 'Valid',
            'last_name': 'Name',
            'birth_year': 1900,
            'death_year': 1990,
            'nationality': 'X',
            'short_bio': 'Bio',
            'biography': 'Bio'
        }
        form = PersonForm(data=form_data)
        self.assertTrue(form.is_valid())


    def test_invalid_death_year(self):
        form_data = {
            'first_name': 'Invalid',
            'last_name': 'Name',
            'birth_year': 1990,
            'death_year': 1900,
            'nationality': 'X',
            'short_bio': 'Bio',
            'biography': 'Bio',
        }
        form = PersonForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('death_year', form.errors)


class InfluenceFormTest(TestCase):
    def setUp(self) -> None:
        self.person1 = Person.objects.create(
            first_name='A',
            last_name='B',
            birth_year=1900,
            nationality='X',
            short_bio='Bio',
            biography='Bio',
        )
        self.person2 = Person.objects.create(
            first_name='C',
            last_name='D',
            birth_year=1901,
            nationality='X',
            short_bio='Bio',
            biography='Bio',
        )


    def test_valid_influence_form(self):
        form_data = {
            'influencer': self.person1.pk,
            'influenced': self.person2.pk,
            'description': 'Some influence'
        }
        form = InfluenceForm(data=form_data)
        self.assertTrue(form.is_valid())


    def test_self_influence_validation(self):
        form_data = {
            'influencer': self.person1.pk,
            'influenced': self.person1.pk,
            'description': 'Self influence',
        }
        form = InfluenceForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('__all__', form.errors)
