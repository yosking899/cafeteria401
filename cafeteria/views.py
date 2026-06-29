from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
from .serializers import *


class CafeteriaViewset(viewsets.ModelViewSet):
    queryset = Cafeteria.objects.all()
    serializer_class = CafeteriaSerializers


class CategoriaViewset(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializers


class RolesViewset(viewsets.ModelViewSet):
    queryset = Roles.objects.all()
    serializer_class = RolesSerializers


class UsuariosViewSet(viewsets.ModelViewSet):
    queryset = Usuarios.objects.select_related(
        'id_rol'
    ).all()
    serializer_class = UsuariosSerializers


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.select_related(
        'id_categoria'
    ).all()
    serializer_class = ProductoSerializers


class PedidoViewSet(viewsets.ModelViewSet):
    queryset = Pedido.objects.select_related(
        'id_usuario'
    ).all()
    serializer_class = PedidoSerializers


class PagoViewSet(viewsets.ModelViewSet):
    queryset = Pago.objects.select_related(
        'id_pedido'
    ).all()
    serializer_class = PagoSerializers


class DetallePedidoViewSet(viewsets.ModelViewSet):
    queryset = DetallePedido.objects.select_related(
        'id_producto'
    ).all()
    serializer_class = DetallePedidoSerializers


@api_view(['POST'])
def login(request):
    email = request.data.get('email')
    password = request.data.get('password')

    try:
        usuario = Usuarios.objects.get(
            email=email,
            password=password
        )

        return Response({
            "mensaje": "Inicio de sesión correcto",
            "id_usuario": usuario.id_usuario,
            "nombre": usuario.nombre,
            "email": usuario.email
        })

    except Usuarios.DoesNotExist:
        return Response(
            {"error": "Correo o contraseña incorrectos"},
            status=401
        )