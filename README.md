# Sistema de Gestión Colegio (Django)

Aplicación web académica desarrollada con Django y PostgreSQL para la administración de estudiantes, docentes, materias, grados, ciclos escolares, calificaciones y control de pagos.

## Vista previa

| Panel administrativo y listado de estudiantes | Formulario de estudiante y gestión de profesores |
| :---: | :---: |
| ![Panel administrativo y listado de estudiantes](docs/screenshots/Diapositiva2.JPG) | ![Formulario de estudiante y gestión de profesores](docs/screenshots/Diapositiva3.JPG) |

## Características principales

- Panel administrativo de Django (`admin/`) configurado para gestionar **Colegio**, **Grados**, **Materias**, **Estudiantes**, **Profesores**, **Ciclos Escolares**, **Bimestres**, **Inscripciones**, **Notas**, **Promedios** y **Control de Pagos**.
- Acción administrativa personalizada (`crearBimestres`) para generar automáticamente los cuatro bimestres de un ciclo escolar seleccionado.
- Cálculo automático de promedios por ciclo escolar (`PromedioCiclo`) y por bimestre (`PromedioBimestre`) al guardar calificaciones en el modelo `Nota`, y generación de boletas de mensualidad al registrar una `Inscripcion`.
- Vistas web públicas con plantillas Bootstrap 5 para consultar estudiantes (`/index/`), consultar inscripciones (`/inscripcion/`), y realizar CRUD básico sobre **Materias** (`/materia/`) y **Profesores** (`/profesor/`).

## Tecnologías utilizadas

- **Backend:** Python (`3.12`), Django (`4.0.4`), Pillow
- **Base de datos:** PostgreSQL (`psycopg2` / `psycopg2-binary`)
- **Frontend:** Django Templates, Bootstrap 5 (CDN), Django Admin
- **Gestión de entorno:** Pipenv (`Pipfile`)

## Contexto y estado del proyecto

Proyecto académico orientado al aprendizaje de modelos relacionales, panel administrativo de Django y plantillas web; no está preparado para su uso en producción.

Limitaciones comprobadas en la implementación actual:
- Las vistas en `appInicial/views.py` (`/index/`, `/inscripcion/`, `/materia/`, `/profesor/`) no requieren autenticación y las operaciones de eliminación en `/materia/` y `/profesor/` se ejecutan mediante peticiones `GET`.
- `settings.py` mantiene `DEBUG = True` y `ALLOWED_HOSTS = ['*']` para entorno de desarrollo local, y en `models.py` el método `save()` de `Inscripcion` está definido dos veces y `Estudiante.save()` sobrescribe `direccion`.
- No incluye seeders ni pruebas automatizadas personalizadas más allá de `appInicial/tests.py` vacío.

## Autor y colaboradores

- **Daniel Alejandro Arita Leiva** — Desarrollo del proyecto (único contribuyente registrado en el historial Git como `DanielLeivaUMG`).
