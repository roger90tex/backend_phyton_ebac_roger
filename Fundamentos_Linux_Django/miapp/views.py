from django.http import HttpResponse
from .models import Libro, Estudiante


def inicio(request):
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 417)
    estudiante1 = Estudiante("Rogelio López", "Cómputo Aplicado", 1)

    mensaje = f"""
    <h1>Actividad práctica Django</h1>
    <p><strong>Título del libro:</strong> {libro1.titulo}</p>
    <p><strong>Autor del libro:</strong> {libro1.autor}</p>
    <p><strong>Nombre del estudiante:</strong> {estudiante1.nombre}</p>
    <p><strong>Carrera:</strong> {estudiante1.carrera}</p>
    """

    return HttpResponse(mensaje)
