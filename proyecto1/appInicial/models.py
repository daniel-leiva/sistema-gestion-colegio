#from audioop import add
#from cgi import print_arguments
#from distutils.command.upload import upload
from string import octdigits
from tabnanny import verbose
from django.db import models
from django.contrib.auth.models import User
from django.db.models import IntegerField, Model
from django.core.validators import MaxValueValidator, MinValueValidator

# Create your models here.

"""Al hacer la base de datos se debe planificar desde antes, 
ya que al agregar una llave foranea el modelo al que se hace referencia debe ir antes, encima de,
por ejemplo: Grado va antes de Estudiante"""

"""Si agregamos, modificamos o eliminamos atributos en los modelos debemos hacer una migración,
ya que las funciones las lee Python"""

"""__str__ es una función reservada de python, funciona para darle nombre a los objetos creados"""


class Colegio(models.Model):
    """Modelo para Guardar datos del Colegio"""
    nombre = models.CharField(max_length=50, null=False, blank=False)
    direccion = models.CharField(max_length=100, null=False, blank=False)
    correoElectronico = models.EmailField(null=False, blank=False)
    telefono = models.IntegerField(null=False, blank=False)
    facebook = models.URLField(null=True, blank=True)
    instragram = models.URLField(null=True, blank=True)
    whatsApp = models.URLField(null=True, blank=True)
    logo = models.ImageField(upload_to='logos/', null=True, blank=True)

    class Meta:
        """Nombre de la tabla en base de datos"""
        db_table = 'Colegio'
        verbose_name_plural = "Datos del Colegio"
    
    def __str__(self):
        return str(self.nombre)



class Grado(models.Model):
    """Modelo para los grados del Colegio"""
    nombre = models.CharField(max_length=50, blank=False, null=False)

    class Meta:
        """Nombre de la DB"""
        db_table = "Grado"
        verbose_name_plural = "Listado de los Grados"

    def __str__(self):
        return str(self.nombre)



class Estudiante(models.Model):
    """Modelo para Guardar datos del Estudiante"""
    nombres = models.CharField(max_length=50, null=False, blank=False)
    apellidos = models.CharField(max_length=50, null=False, blank=False)
    fechaNacimiento = models.DateField(null=False, blank=False)
    CUIEstudiante = models.CharField(max_length=13, null=False, blank=False)
    nombreEncargado = models.CharField(max_length=100, null=False, blank=False)
    telefonoEncargado = models.IntegerField(null=False, blank=False)
    grado = models.ForeignKey(Grado, on_delete=models.PROTECT)
    fotoEstudiante = models.ImageField(upload_to='fotoEstudiante/', null=True, blank=True)
    direccion = models.CharField(max_length=30, blank=False, null=False, default="-")

    class Meta:
        """Nombre de la tabla en base de datos"""
        db_table = 'Estudiante'
        verbose_name_plural = "Listado de los Estudiantes"

    def __str__(self):
        return str(self.nombres) + " " + (self.apellidos)

    def save(self, *args, **kwargs):
        self.direccion = "Su Casa"
        super(Estudiante, self).save(*args, **kwargs)



class Materia(models.Model):
    """Modelo para Guardar materias del Estudiante"""
    nombre = models.CharField(max_length=50, blank=False, null=False)
    grado = models.ForeignKey(Grado, on_delete=models.PROTECT)
    
    class Meta:
        """Nombre de la DB"""
        db_table = 'Materia'
        verbose_name_plural = "Listado de las Materias"

    def __str__(self):
        return str(self.nombre)



class Profesor(models.Model):
    """Modelo para Guardar profesores del Estudiante"""
    nombre = models.CharField(max_length=50, blank=False, null=False)
    apellido = models.CharField(max_length=50, blank=False, null=False)
    grado = models.ForeignKey(Grado, on_delete=models.PROTECT)
    materia = models.ForeignKey(Materia, on_delete=models.PROTECT)
    fotoProfesor = models.ImageField(upload_to='fotoProfesor/', null=True, blank=True)

    class Meta:
        """Nombre de la DB"""
        db_table = 'Profesor'
        verbose_name_plural = "Listado de los Profesores"



class Inscripcion(models.Model):
    """Modelo para registro de Inscripciones"""
    fecha_hora = models.DateTimeField(auto_now_add=True)
    estudiante = models.ForeignKey(Estudiante, on_delete=models.PROTECT)
    grado = models.ForeignKey(Grado, on_delete=models.PROTECT)
    usuario = models.ForeignKey(User, on_delete=models.PROTECT)

    class Meta:
        db_table = 'Inscripción'
        verbose_name_plural = "Registro de Inscripciones"    

    def __str__(self):
        return str(self.estudiante)

    def save(self, *args, **kwargs):
        usuario = User.objects.get(pk=1)
        self.usuario = usuario
        super(Inscripcion, self).save(*args, **kwargs)

    def save(self, *args, **kwargs):
        x = User.objects.get(pk=1)
        self.usuario = x
        ciclo_escolar = CicloEscolar.objects.latest('año')
        boleta = 10
        counter = 0
        while counter < boleta:
            ControlPago.objects.create(
                cuota = 350.00,
                mora = 0.00,
                total_pagado = 0.00,
                estudiante = self.estudiante,
                ciclo_escolar = ciclo_escolar,
            )
            counter = counter + 1
        super(Inscripcion, self).save(*args, **kwargs)



class CicloEscolar(models.Model):
    """Modelo para registro del ciclo escolar"""
    año = models.IntegerField(validators=[MaxValueValidator(9999), MinValueValidator(0)], blank=False, null=False)

    class Meta:
        db_table = 'Ciclo_Escolar'
        verbose_name_plural = "Ciclos Escolares"

    def __str__(self):
        return str(self.año)



class Bimestre(models.Model):
    """Modelo para registro del Bimestre"""
    unidad = models.CharField(max_length=20, blank=False, null=False)
    ciclo_escolar = models.ForeignKey(CicloEscolar, on_delete=models.PROTECT)

    class Meta:
        db_table = "Bimestre"
        verbose_name_plural = "Bimestres del Ciclo"

    def __str__(self):
        return str(self.unidad)



class Nota(models.Model):
    """Modelo para registro de las Notas"""
    estudiante = models.ForeignKey(Estudiante, on_delete=models.PROTECT)
    grado = models.ForeignKey(Grado, on_delete=models.PROTECT)
    materia = models.ForeignKey(Materia, on_delete=models.PROTECT)
    punteo = models.IntegerField(validators=[MaxValueValidator(100), MinValueValidator(0)], blank=False, null=False)
    bimestre = models.ForeignKey(Bimestre, on_delete=models.PROTECT)
    ciclo_escolar = models.ForeignKey(CicloEscolar, on_delete=models.PROTECT)
    
    class Meta:
        db_table = "Nota"
        verbose_name_plural = "Registro de las Notas"

    def __str__(self):
        return str(self.punteo)



    #Registro de Promedio por Ciclo:
    def save(self, *args, **kwargs):
        """Reescribiendo la función Save"""

        punteos_por_materia = Nota.objects.filter(ciclo_escolar = self.ciclo_escolar).filter(materia = self.materia).filter(estudiante = self.estudiante)
        promedio_ciclo = self.punteo
        for x in punteos_por_materia:
            print(x)
            promedio_ciclo = promedio_ciclo + x.punteo
        promedio_ciclo = promedio_ciclo / 4

        verificar_existencia_promedio_ciclo = PromedioCiclo.objects.filter(ciclo_escolar = self.ciclo_escolar).filter(materia = self.materia).filter(estudiante = self.estudiante)

        if not verificar_existencia_promedio_ciclo:
            #Crear Promedio
            PromedioCiclo.objects.create(
                estudiante = self.estudiante,
                materia = self.materia,
                ciclo_escolar = self.ciclo_escolar,
                promedio = promedio_ciclo
            )
        else:
            #Modificar Promedio
            promedio_modificar = PromedioCiclo.objects.filter(ciclo_escolar = self.ciclo_escolar).filter(materia = self.materia).filter(estudiante = self.estudiante)

            for promedio_up in promedio_modificar:
                promedio_up.promedio = promedio_ciclo
                promedio_up.save()


        punteos_por_bimestre = Nota.objects.filter(estudiante = self.estudiante).filter(ciclo_escolar = self.ciclo_escolar).filter(bimestre = self.bimestre)
        promedio_bimestre = self.punteo
        materias = 1
        for y in punteos_por_bimestre:
            promedio_bimestre = promedio_bimestre + y.punteo
        materias = materias + 1
        promedio_bimestre = promedio_bimestre / materias

        verificar_existencia_promedio_bimestre = PromedioBimestre.objects.filter(ciclo_escolar = self.ciclo_escolar).filter(bimestre = self.bimestre).filter(estudiante = self.estudiante)

        if verificar_existencia_promedio_bimestre:
            #Modificar Promedio
            promedio_modificar = PromedioBimestre.objects.filter(ciclo_escolar = self.ciclo_escolar).filter(bimestre = self.bimestre).filter(estudiante = self.estudiante)

            for promedio_up in promedio_modificar:
                promedio_up.promedio = promedio_bimestre
                promedio_up.save()
        else:
            #Crear Promedio
            PromedioBimestre.objects.create(
                estudiante = self.estudiante,
                ciclo_escolar = self.ciclo_escolar,
                bimestre = self.bimestre,
                promedio = promedio_bimestre,
            )
        super(Nota, self).save(*args, **kwargs)

"""El primer filtro "ciclo_escolar" hace referencia a la variable dentro de "PromedioCiclo", y luego el self.ciclo_escolar se 
referencia al "ciclo_escolar" dentro del mismo modelo, en este caso "Nota".
-self.ciclo_escolar: De la nota que estoy agregando, traiga el ciclo
-Se lee: ciclo_escolar es igual a: el ciclo_escolar que estoy ingresando"""



class TipoPago(models.Model):
    """Modelo para registro de los Tipos de Pago que acepta el Colegio"""
    ACTIVO = "A"
    INACTIVO = "I"

    ESTADO_TIPO = (
        (ACTIVO, "Activo"),
        (INACTIVO, "Inactivo"),
    )

    tipo = models.CharField(max_length=50, blank=True, null=True)
    estado = models.CharField(max_length=1, choices=ESTADO_TIPO, default=ACTIVO)

    class Meta:
        db_table = "TipoPago"
        verbose_name_plural = "Tipos de Pagos Aceptados"

    def __str__(self):
        return str(self.tipo)



class ControlPago(models.Model):
    """Modelo para el registro de Pagos de Colegiatura"""
    PAGADO = "1"
    NO_PAGADO = "0"

    ESTADO_PAGO = (
        (PAGADO, "Pagado"),
        (NO_PAGADO, "No se ha Pagado"),
    )

    fecha = models.DateTimeField(auto_now_add=True)
    cuota = models.DecimalField(decimal_places=2, max_digits=6)
    mora = models.DecimalField(decimal_places=2, max_digits=6)
    total_pagado = models.DecimalField(decimal_places=2, max_digits=6)
    estado = models.CharField(max_length=1, choices=ESTADO_PAGO, default=NO_PAGADO)
    estudiante = models.ForeignKey(Estudiante, on_delete=models.PROTECT)
    ciclo_escolar = models.ForeignKey(CicloEscolar, on_delete=models.PROTECT)
    tipo_pago = models.ForeignKey(TipoPago, on_delete=models.PROTECT, blank=True, null=True)

    class Meta:
        db_table = 'Mensualidad'
        verbose_name_plural= "Control de Pagos"

    def __str__(self):
        return str(self.estudiante)



class PromedioCiclo(models.Model):
    """Registro de Promedio del Año"""
    estudiante = models.ForeignKey(Estudiante, on_delete=models.PROTECT)
    materia = models.ForeignKey(Materia, on_delete=models.PROTECT)
    ciclo_escolar = models.ForeignKey(CicloEscolar, on_delete=models.PROTECT)
    promedio = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        db_table =  'PromedioCiclo'
        verbose_name_plural = 'Promedio por Ciclo Escolar'

    def __str__(self):
        return str(self.estudiante)
    


class PromedioBimestre(models.Model):
    """Registro de Promedio por Bimestre"""

    estudiante = models.ForeignKey(Estudiante, on_delete=models.PROTECT)
    bimestre = models.ForeignKey(Bimestre, on_delete=models.PROTECT)
    ciclo_escolar = models.ForeignKey(CicloEscolar, on_delete=models.PROTECT)
    promedio =  models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        db_table = 'PromedioBimestre'
        verbose_name_plural = 'Promedio por Bimestre'
    
    def __str__(self):
        return str(self.estudiante)


