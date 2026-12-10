from django.db.models import Q
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Producto, Cliente
from .forms import ProductoForm, ClienteForm

# VISTAS DEL MÓDULO DE PRODUCTOS

class ProductoListView(ListView):
    model = Producto
    template_name = 'inventario/productos_lista.html'
    context_object_name = 'productos'
    paginate_by = 6  # Paginación a 6 elementos por página

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')  # Captura el parámetro ?q= de la URL
        if query:
            # Filtro inteligente con Q objects: Nombre OR Código de Barras OR Nombre de Categoría
            queryset = queryset.filter(
                Q(nombre__icontains=query) |
                Q(codigo_barras__icontains=query) |
                Q(categoria__nombre__icontains=query)
            )
        return queryset.order_by('-id')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Conserva el parámetro buscado en la plantilla para la paginación
        context['query'] = self.request.GET.get('q', '')
        return context


class ProductoDetailView(DetailView):
    model = Producto
    template_name = 'inventario/producto_detalle.html'
    context_object_name = 'producto'


class ProductoCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'inventario/producto_form.html'
    success_url = reverse_lazy('web_lista_productos')
    success_message = "¡El producto '%(nombre)s' fue registrado exitosamente!"


class ProductoUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'inventario/producto_form.html'
    success_url = reverse_lazy('web_lista_productos')
    success_message = "¡El producto '%(nombre)s' se actualizó correctamente!"


class ProductoDeleteView(LoginRequiredMixin, DeleteView):
    model = Producto
    template_name = 'inventario/producto_confirm_delete.html'
    success_url = reverse_lazy('web_lista_productos')

    def delete(self, request, *args, **kwargs):
        obj = self.get_object()
        messages.warning(self.request, f"El producto '{obj.nombre}' fue eliminado del inventario.")
        return super().delete(request, *args, **kwargs)


# VISTAS DEL MÓDULO DE CLIENTES

class ClienteListView(ListView):
    model = Cliente
    template_name = 'inventario/clientes_lista.html'
    context_object_name = 'clientes'
    paginate_by = 10


class ClienteCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'inventario/cliente_form.html'
    success_url = reverse_lazy('web_lista_clientes')
    success_message = "¡Cliente '%(nombre)s' registrado correctamente!"