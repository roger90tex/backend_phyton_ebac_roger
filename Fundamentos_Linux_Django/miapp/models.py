from django.db import models


class Libro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def mostrar_info(self):
        return f"Libro: {self.titulo}, Autor: {self.autor}, Páginas: {self.paginas}"


class Estudiante:
    def __init__(self, nombre, carrera, semestre):
        self.nombre = nombre
        self.carrera = carrera
        self.semestre = semestre

    def mostrar_info(self):
        return f"Estudiante: {self.nombre}, Carrera: {self.carrera}, Semestre: {self.semestre}"
