from email import message
from multiprocessing import context
from pyexpat.errors import messages
from webbrowser import get
from django.shortcuts import render
from django.template import loader
from django.http import HttpResponse
#import pkg_resources
from appInicial.models import *
from django.contrib import messages

# Create your views here.

def  index(request):
    template = loader.get_template('index.html')

    if request.method == 'GET':
        print("METODO GET")
    
    if request.method == "POST":
        print("METODO POST")

    titulo = "INICIO"
    estudiante = Estudiante.objects.get(pk=1)
    estudiantes = Estudiante.objects.all()
    context = {
        #Con la primer variable puedo usar el template y le doy nombre, y con el segundo le doy valor"""
        'titulo': titulo,
        'estudiante':estudiante,
        'estudiantes': estudiantes,
    }

    return HttpResponse(template.render(context, request))


def segundapagina(request):
    template = loader.get_template('segundapagina.html')
    
    if request.method == 'GET':
        print("METODO GET")
    
    if request.method == 'POST':
        print("METODO POST")
    
    titulo = 'INICIO'
    context = {
        'titulo': titulo
    }
    
    return HttpResponse(template.render(context, request))


def inscripcion(request):
    template = loader.get_template('inscripcion.html')

    if request.method == 'GET':
        print("METODO GET")
    
    if request.method == 'POST':
        print("METODO POST")
    
    titulo = "Inscripciones"
    inscripciones = Inscripcion.objects.all()
    context = {
        'titulo': titulo,
        'inscripciones': inscripciones
    }

    return HttpResponse(template.render(context,request))


def profesor(request):
    template = loader.get_template('profesores.html')
    #Verificar en que metodo lo estamos recibiendo
    if request.method == 'GET':
        id_eliminar = request.GET.get("id_Eliminar", None)
        Profesor.objects.filter(pk=id_eliminar).delete()

    if request.method == 'POST':
        nombre = request.POST.get("nombre", None)
        apellido = request.POST.get("apellido", None)
        grado = request.POST.get("grado", None)
        materia = request.POST.get("materia", None)
        identificador = request.POST.get("identificador", None)
        comodin = request.POST.get("comodin", None)

        #Debemos crear una instancia pues grado y materia son llaves foraneas
        gradoInstancia = Grado.objects.get(nombre=grado)
        materiaInstancia = Materia.objects.get(nombre=materia)

        if comodin == "agregar":
            Profesor.objects.create(
                nombre = nombre,
                apellido = apellido,
                grado = gradoInstancia,
                materia =materiaInstancia,
            )

        if comodin == "modificar":
            Profesor.objects.filter(pk=identificador).update(
                nombre = nombre,
                apellido = apellido,
                grado = gradoInstancia,
                materia = materiaInstancia,
            )
 
        #Primero irá el nombre del atributo en el modelo y el segundo es la variable que tiene el dato a guardar
        #nombre=grado: primero el nombre del atributo a obtener dentro del modelo, luego el nombre de la variable a utilizar
    
    titulo = "Profesores"
    lista_profesores = Profesor.objects.all()
    context = {
        'titulo':titulo,
        'profesores':lista_profesores,
    }

    return HttpResponse(template.render(context, request))


def materia (request):
    template = loader.get_template('materia.html')

    if request.method == 'GET':
        id_eliminar = request.GET.get("id_Eliminar", None)
        print("El ID del elemento a eliminar es: " + str(id_eliminar))

        try:
            Materia.objects.filter(pk=id_eliminar).delete
        except:
            messages.error(request, "No se puede eliminar porque esta siendo utilizado en otro modelo")
                        

    if request.method == 'POST':
        materia = request.POST.get('materia', None)
        grado = request.POST.get('grado', None)
        gradoInstancia = Grado.objects.get(pk=grado)
        comodin = request.POST.get("comodin", None)
        identificador = request.POST.get("identificador", None)

        if comodin == "agregar":
            Materia.objects.create(
            nombre = materia,
            grado = gradoInstancia,
        )

        if comodin == "modificar":
            Materia.objects.filter(pk=identificador).update(
                nombre = materia,
                grado = gradoInstancia,
            )


    lista_materias = Materia.objects.all()
    lista_grados = Grado.objects.all()

    titulo = "Materia"
    context = {
        'titulo': titulo,
        'lista_materias': lista_materias,
        'lista_grados': lista_grados,
    }

    return HttpResponse(template.render(context, request))

