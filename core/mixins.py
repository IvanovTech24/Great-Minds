from django.core.exceptions import PermissionDenied
from django.contrib.auth.mixins import LoginRequiredMixin



class OwnerOrEditorRequiredMixin(LoginRequiredMixin):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return super().dispatch(request, *args, **kwargs)

        obj = self.get_object()

        if request.user.groups.filter(name='Editors').exists():
            return super().dispatch(request, *args, **kwargs)

        if obj.created_by == request.user:
            return super().dispatch(request, *args, **kwargs)

        raise PermissionDenied("You don't have permission to edit this object.")


class AuthorRequiredMixin:
    def form_valid(self, form):
        obj = form.instance

        if not obj.pk:
            obj.created_by = self.request.user

        return super().form_valid(form)