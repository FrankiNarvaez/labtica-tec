# Moodle - Documentación de Despliegue y Configuración

Este documento describe el proceso completo de despliegue, configuración y verificación de Moodle, incluyendo evidencias visuales de cada paso.

## 0. Proceso de Ejecución - Docker Compose

### Prerrequisitos

Antes de iniciar el despliegue, asegúrate de tener instalado:
- Docker
- Docker Compose

### Pasos para ejecutar el proyecto

1. **Clonar o navegar al directorio del proyecto**
   ```bash
   git clone https://github.com/frankinarvaez/labtica-tec.git
   cd moodle
   ```

2. **Iniciar los contenedores**
   ```bash
   docker-compose up -d
   ```
   
   Este comando:
   - Descarga las imágenes necesarias (si no están presentes)
   - Crea y inicia los contenedores en modo detached (segundo plano)
   - Configura la red entre los servicios

4. **Verificar que los contenedores estén ejecutándose**
   ```bash
   docker-compose ps
   ```

5. **Ver los logs**
  Esto puede ser util por si algo falla y necesitamos saber que fallo.

   ```bash
   # Ver todos los logs
   docker-compose logs
   
   # Ver logs de un servicio específico
   docker-compose logs moodle-app
   docker-compose logs moodle-db
   ```

6. **Acceder a la aplicación**
   Una vez que los contenedores estén ejecutándose, se  podrá acceder a Moodle através del navegador web en:
   - `http://localhost:8080`

### Comandos

```bash
# Detener los contenedores
docker-compose down

# Detener y eliminar volúmenes
docker-compose down -v

# Eliminar un volumen
docker volume rm <nombe del volumen>
```

## 1. Evidencias de despliegue

### Completar el instalador web hasta ver Sitio funcionando

El primer paso del proceso de despliegue involucra completar la instalación web de Moodle hasta obtener un sitio completamente funcional.

![Página Inicial](evidencias_moodle/pagina_inicial.png)
*Figura 1: Página inicial de Moodle después de completar la instalación*

![Inicio Admin](evidencias_moodle/inicio_admin.png)
*Figura 2: Panel de administración de Moodle funcionando correctamente*

## 2. Configuración

### Crear 1 categoría y 1 curso de prueba

Una vez que el sitio está funcionando, el siguiente paso es crear la estructura básica con categorías y cursos.

![Crear Curso](evidencias_moodle/crear_curso.png)
*Figura 3: Proceso de creación de un nuevo curso*

![Curso Creado](evidencias_moodle/curso_creado.png)
*Figura 4: Confirmación del curso creado exitosamente*

### Crear 1 usuario estudiante y matricularlo en el curso

La configuración incluye la creación de usuarios estudiantes y su matriculación en los cursos correspondientes.

![Crear Estudiante](evidencias_moodle/crear_estudiante.png)
*Figura 5: Proceso de creación de un usuario estudiante*

![Agregar Estudiante al Curso](evidencias_moodle/agregar_estudiante_curso.png)
*Figura 6: Matriculación del estudiante en el curso*

## 3. Verificación

### Confirmar que se puede iniciar sesión como admin y como estudiante

Es importante verificar que ambos tipos de usuarios pueden acceder correctamente al sistema.

![Inicio Estudiante](evidencias_moodle/inicio_estuiante.png)
*Figura 7: Vista del panel del estudiante después del inicio de sesión*

### Instalar al menos 1 plugin desde el directorio oficial

La instalación de plugins es una funcionalidad clave que debe verificarse durante el proceso de implementación.

![Instalar Plugin - Paso 1](evidencias_moodle/instalar_plugin_1.png)
*Figura 8: Inicio del proceso de instalación de plugin*

![Instalar Plugin - Paso 2](evidencias_moodle/instalar_plugin_2.png)
*Figura 9: Selección del plugin desde el directorio oficial*

![Instalar Plugin - Paso 3](evidencias_moodle/instalar_plugin_3.png)
*Figura 10: Configuración del plugin seleccionado*

![Instalar Plugin - Paso 4](evidencias_moodle/instalar_plugin_4.png)
*Figura 11: Proceso de descarga e instalación*

![Instalar Plugin - Paso 5](evidencias_moodle/instalar_plugin_5.png)
*Figura 12: Verificación de la instalación del plugin*

![Instalar Plugin - Paso 6](evidencias_moodle/instalar_plugin_6.png)
*Figura 13: Confirmación final de la instalación exitosa del plugin*

### Asegurar que los archivos se suben correctamente en el curso

La funcionalidad de subida de archivos es fundamental para el funcionamiento del curso.

![Subir Recurso](evidencias_moodle/subir_recurso.png)
*Figura 14: Proceso de subida de recursos al curso*

![Recurso Subido](evidencias_moodle/recurso_subido.png)
*Figura 15: Confirmación del recurso subido exitosamente*

![Recurso Subido - Vista 2](evidencias_moodle/recurso_subido_2.png)
*Figura 16: Vista alternativa del recurso subido en el curso*

## Tecnologías Utilizadas

- **Moodle**: Plataforma de aprendizaje en línea (version 4.5)
- **Docker**: Para containerización
- **MySQL**: Base de datos (version 8.4)
- **PHP**: Lenguaje de programación del core de Moodle

## Estructura del Proyecto

```
├── docker-compose.yml          # Configuración de Docker
├── data/
│   ├── moodle/                # Código fuente de Moodle
│   └── moodledata/            # Datos de Moodle
├── evidencias_moodle/         # Capturas de pantalla del proceso
└── mysql-init/                # Scripts de inicialización de MySQL
```