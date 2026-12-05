from django.test import TestCase
from django.core.exceptions import ValidationError
from encyclopedia.models import Person


class SluggedModelMixinTest(TestCase):
    def test_build_slug(self):
        person = Person(
            first_name='Leonardo',
            last_name='da Vinci',
        )

        slug = person._build_slug()

        self.assertEqual(slug, 'leonardo-da-vinci')


    def test_clean_raises_error_for_duplicate_slug(self):
        Person.objects.create(
            first_name='Test',
            last_name='User',
            birth_year=1900,
            nationality='Test',
            short_bio='Bio',
            biography='Bio',
        )
        person2 = Person(
            first_name='Test',
            last_name='User',
            birth_year=1901,
            nationality='Test',
            short_bio='Bio',
            biography='Bio',
        )

        with self.assertRaises(ValidationError):
            person2.clean()
