from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Entry
from .forms import EntryForm
from django.contrib.auth import logout
from django.shortcuts import redirect, render

# List entries (only for logged-in user)
class EntryListView(LoginRequiredMixin, ListView):
    model = Entry
    template_name = "diary/entry_list.html"
    context_object_name = "entries"

    def get_queryset(self):
        return Entry.objects.filter(user=self.request.user).order_by("-created_at")

# Add new entry
class AddEntryView(LoginRequiredMixin, CreateView):
    model = Entry
    form_class = EntryForm
    template_name = "diary/entry_form.html"
    success_url = reverse_lazy("entry_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

# Edit entry
class EditEntryView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Entry
    form_class = EntryForm
    template_name = "diary/entry_form.html"
    success_url = reverse_lazy("entry_list")

    def test_func(self):
        entry = self.get_object()
        return entry.user == self.request.user

# Delete entry
class DeleteEntryView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Entry
    template_name = "diary/entry_confirm_delete.html"
    success_url = reverse_lazy("entry_list")

    def test_func(self):
        entry = self.get_object()
        return entry.user == self.request.user
def logout_view(request):
    if request.method == 'POST':  # <- this can cause 405 on GET
        logout(request)
        return render(request, 'logged_out.html')
    else:
        # Either redirect or allow GET
        logout(request)
        return render(request, 'logged_out.html')