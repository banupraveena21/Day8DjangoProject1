
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Book
from .forms import BookForm

# Book list with search, pagination, ordering
class BookListView(ListView):
    model = Book
    paginate_by = 5
    context_object_name = 'books'
    template_name = 'bookstore/book_list.html'

    def get_queryset(self):
        queryset = Book.objects.all()
        q = self.request.GET.get('q')
        ordering = self.request.GET.get('ordering', 'title')
        if q:
            queryset = queryset.filter(title__icontains=q)
        return queryset.order_by(ordering)

# Book detail with discounted price in context
class BookDetailView(DetailView):
    model = Book
    template_name = 'bookstore/book_detail.html'
    context_object_name = 'book'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['discounted_price'] = self.object.get_discounted_price()
        return context

# Admin-only Create/Update/Delete
class AdminRequiredMixin(LoginRequiredMixin):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            return redirect('book-list')  # Or raise 403
        return super().dispatch(request, *args, **kwargs)

class BookCreateView(AdminRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'bookstore/book_form.html'
    success_url = '/'

class BookUpdateView(AdminRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'bookstore/book_form.html'
    success_url = '/'

class BookDeleteView(AdminRequiredMixin, DeleteView):
    model = Book
    template_name = 'bookstore/book_confirm_delete.html'
    success_url = '/'
