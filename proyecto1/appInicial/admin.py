from django.contrib import admin
from .models import *

# Register your models here.

@admin.action(description="Crear Bimestres del Ciclo Escolar")
def crearBimestres(modeladmin, requert, queryset):
    lista_unidades = ["Primer Bimestre", "Segundo Bimestre", "Tercer Bimestre", "Cuarto Bimestre",]
    counter = 0
    for obj in queryset:
        instancia_ciclo_escolar = CicloEscolar.objects.get(año=obj.año)
        for x in lista_unidades:

            Bimestre.objects.create(
                unidad = lista_unidades[counter],
                ciclo_escolar = instancia_ciclo_escolar,
            )
            counter = counter + 1
        counter = 0


class ColegioAdmin(admin.ModelAdmin):
    list_display = ("nombre", "direccion", "telefono", "correoElectronico",)
    search_fields = ("nombre",)


class EstudianteAdmin(admin.ModelAdmin):
    list_display = ("nombres", "apellidos", "fechaNacimiento", "nombreEncargado", "telefonoEncargado", "grado",)
    search_fields = ("nombres",)
    list_filter = ("grado",)


class GradoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "id",)
    search_fields = ("nombre",)


class MateriaAdmin(admin.ModelAdmin):
    # list_display: Muestra las columnas que deseedmos
    list_display = ("nombre","grado",)
    # search_fields: Campos en los que podemos buscar
    search_fields = ("nombre",)
    # list_filter: 
    list_filter = ("grado",)


class ProfesorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "apellido",)
    search_fields = ("nombre",)


class InscripcionAdmin(admin.ModelAdmin):
    list_display = ("estudiante", "grado", "fecha_hora",)


class CicloEscolarAdmin(admin.ModelAdmin):
    list_display = ("año",)
    actions = [crearBimestres,]

    def get_actions(self, request):
        actions = super().get_actions(request)
        if not request.user.is_superuser:
            if 'delete_selected' in actions:
                del actions['delete_selected']
        return actions


class BimestreAdmin(admin.ModelAdmin):
    list_display = ("unidad", "ciclo_escolar",)


class NotaAdmin(admin.ModelAdmin):
    list_display = ("estudiante", "grado", "materia", "punteo", "bimestre", "ciclo_escolar",)


class TipoPagoAdmin(admin.ModelAdmin):
    list_display = ("tipo", "estado",)


class ControlPagoAdmin(admin.ModelAdmin):
    list_display = ("estudiante", "fecha", "cuota", "mora", "total_pagado", "estado",)


class PromedioCicloAdmin(admin.ModelAdmin):
    list_display = ("estudiante", "materia", "ciclo_escolar", "promedio",)


class PromedioBimestreAdmin(admin.ModelAdmin):
    list_display = ("estudiante", "bimestre", "ciclo_escolar", "promedio",)




admin.site.register(Colegio, ColegioAdmin)
admin.site.register(Estudiante, EstudianteAdmin)
admin.site.register(Grado, GradoAdmin)
admin.site.register(Materia, MateriaAdmin)
admin.site.register(Profesor, ProfesorAdmin)
admin.site.register(Inscripcion, InscripcionAdmin)
admin.site.register(CicloEscolar, CicloEscolarAdmin)
admin.site.register(Bimestre, BimestreAdmin)
admin.site.register(Nota, NotaAdmin)
admin.site.register(TipoPago, TipoPagoAdmin)
admin.site.register(ControlPago, ControlPagoAdmin)
admin.site.register(PromedioCiclo, PromedioCicloAdmin)
admin.site.register(PromedioBimestre, PromedioBimestreAdmin)

