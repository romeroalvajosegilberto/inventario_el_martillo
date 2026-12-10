from django.urls import path
from . import views

urlpatterns = [
    # Rutas del Módulo de Productos
    path('web/productos/', views.ProductoListView.as_view(), name='web_lista_productos'),
    path('web/productos/<int:pk>/', views.ProductoDetailView.as_view(), name='web_detalle_producto'),
    path('web/productos/nuevo/', views.ProductoCreateView.as_view(), name='web_crear_producto'),
    path('web/productos/<int:pk>/editar/', views.ProductoUpdateView.as_view(), name='web_editar_producto'),
    path('web/productos/<int:pk>/eliminar/', views.ProductoDeleteView.as_view(), name='web_eliminar_producto'),

    # Rutas del Módulo de Clientes
    path('web/clientes/', views.ClienteListView.as_view(), name='web_lista_clientes'),
    path('web/clientes/nuevo/', views.ClienteCreateView.as_view(), name='web_crear_cliente'),
]