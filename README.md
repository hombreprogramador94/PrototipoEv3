# Prototipo E-commerce "Revinem" (Ingeniería de Software)

Este es el prototipo funcional para la Etapa 3, desarrollado con Django y Bootstrap.

## 🚀 Instrucciones de Instalación

1.  **Clonar el Repositorio:**
    ```bash
    git clone [Pega la URL de tu repositorio GitHub aquí]
    cd ev3_prototipo
    ```

2.  **Crear y Activar Entorno Virtual:**
    (Se recomienda usar Python 3.12)
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Instalar Dependencias:**
    Se instalará Django y Pillow desde el "índice".
    ```bash
    pip install -r requirements.txt
    ```

4.  **Aplicar Migraciones:**
    Esto creará el archivo de base de datos `db.sqlite3` con todas las tablas.
    ```bash
    python manage.py migrate
    ```

5.  **Crear un Superusuario (Admin):**
    Para acceder al panel de admin en `/admin/`.
    ```bash
    python manage.py createsuperuser
    ```

6.  **Correr el Servidor:**
    ```bash
    python manage.py runserver
    ```

7.  **¡Listo!**
    Accede al sitio en `http://127.0.0.1:8000/`.