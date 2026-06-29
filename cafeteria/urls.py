from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r"usuarios", UsuariosViewSet)
router.register(r"productos", ProductoViewSet)
router.register(r"pedidos", PedidoViewSet)
router.register(r"pagos", PagoViewSet)
router.register(r"detalles", DetallePedidoViewSet)
router.register(r"cafeteria", CafeteriaViewset)
router.register(r"rol", RolesViewset)
router.register(r"categoria", CategoriaViewset)

urlpatterns = [
    path("api/", include(router.urls)),
    path("api/login/", login, name="login"),
]