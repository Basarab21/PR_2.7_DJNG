from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Product

class ProductListView(ListView):
    model = Product
    context_object_name = 'object_list' 
    template_name = 'warehouse/product_list.html'

class ProductDetailView(DetailView):
    model = Product
    template_name = 'warehouse/product_detail.html'

class ProductCreateView(CreateView):
    model = Product
    fields = ['name', 'brand', 'size', 'color', 'price'] 
    template_name = 'warehouse/product_form.html'

class ProductUpdateView(UpdateView):
    model = Product
    fields = ['name', 'brand', 'size', 'color', 'price']
    template_name = 'warehouse/product_form.html'

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'warehouse/product_confirm_delete.html'
    success_url = reverse_lazy('products_list')