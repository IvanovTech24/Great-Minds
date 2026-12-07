from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, UpdateView, DetailView, DeleteView, TemplateView
from accounts.forms import RegisterForm, LoginForm, ProfileEditForm
from accounts.models import Profile, Favorite
from encyclopedia.models import Person, Quote, Influence
from gallery.models import Work, Category
from django.db import models


UserModel = get_user_model()


class RegisterCustomUserView(CreateView):
    model = UserModel
    form_class = RegisterForm
    template_name = 'accounts/custom_user/register.html'
    success_url = reverse_lazy('accounts:login')


class LoginCustomUserView(LoginView):
    form_class = LoginForm
    template_name = 'accounts/custom_user/login.html'


class LogoutCustomUserView(LogoutView):
    next_page = reverse_lazy('core:home')
    template_name = 'accounts/custom_user/logout.html'


class ProfileDetailView(LoginRequiredMixin, DetailView):
    model = Profile
    template_name = 'accounts/profile/profile-detail.html'
    context_object_name = 'profile'

    def get_object(self, queryset=None):
        return self.request.user.profile

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['favorites'] = Favorite.objects.filter(user=self.request.user).select_related('person')
        context['favorites_count'] = context['favorites'].count()
        return context


class ProfileEditView(LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = ProfileEditForm
    template_name = 'accounts/profile/profile-edit.html'
    success_url = reverse_lazy('accounts:profile')

    def get_object(self, queryset=None):
        return self.request.user.profile


class ProfileDeleteView(LoginRequiredMixin, DeleteView):
    model = Profile
    template_name = 'accounts/profile/profile-delete.html'
    success_url = reverse_lazy('core:home')

    def get_object(self, queryset=None):
        return self.request.user.profile


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/dashboard/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user

        my_people = Person.objects.filter(created_by=user)
        my_quotes = Quote.objects.filter(created_by=user)
        my_influences = Influence.objects.filter(created_by=user)
        my_works = Work.objects.filter(created_by=user)
        my_categories = Category.objects.filter(created_by=user)

        search_query = self.request.GET.get('search')
        if search_query:
            my_people = my_people.filter(
                models.Q(first_name__icontains=search_query) |
                models.Q(last_name__icontains=search_query)
            )
            my_quotes = my_quotes.filter(text__icontains=search_query)
            my_works = my_works.filter(title__icontains=search_query)
            my_categories = my_categories.filter(name__icontains=search_query)
            my_influences = my_influences.filter(description__icontains=search_query)


        context['stats'] = {
            'total_people': my_people.count(),
            'total_quotes': my_quotes.count(),
            'total_influences': my_influences.count(),
            'total_works': my_works.count(),
            'total_categories': my_categories.count(),
            'total_favorites': user.favorites.count() if hasattr(user, 'favorites') else 0,
        }


        context['my_people'] = my_people
        context['my_quotes'] = my_quotes
        context['my_influences'] = my_influences
        context['my_works'] = my_works
        context['my_categories'] = my_categories

        return context


class ToggleFavoriteView(LoginRequiredMixin, View):
    def post(self, request, person_slug):
        person = get_object_or_404(Person, slug=person_slug)
        favorite, created = Favorite.objects.get_or_create(user=request.user, person=person)
        if not created:
            favorite.delete()
        return redirect('encyclopedia:detail', slug=person_slug)