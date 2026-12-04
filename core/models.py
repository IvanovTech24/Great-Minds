from django.db import models
from django.core.exceptions import ValidationError
from django.utils.text import slugify
from django.conf import settings


class SluggedModelMixin(models.Model):
    slug_source_field = None
    
    class Meta:
        abstract = True
        
    def _build_slug(self) -> str:
        if not self.slug_source_field:
            raise NotImplementedError(
                f"{self.__class__.__name__} must define 'slug_source_field'."
            )
        source_value = getattr(self, self.slug_source_field)
        return slugify(source_value)
    
    def clean(self):
        super().clean()
        if not self.slug:
            self.slug = self._build_slug()
            
        qs = self.__class__.objects.filter(slug=self.slug)
        if self.pk:
            qs = qs.exclude(pk=self.pk)
        if qs.exists():
            raise ValidationError(
                {"slug": "An object with this slug already exists."
                         "Please choose a different name/title."}
            )
        
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = self._build_slug()
        super().save(*args, **kwargs)


class AuthoredModelMixin(models.Model):
    created_by = models.ForeignKey(
        to=settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Created By',
        editable=False,
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Created At'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Last Update'
    )

    class Meta:
        abstract = True
