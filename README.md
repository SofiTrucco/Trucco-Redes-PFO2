# PFO 2 - Sistema de Gestión de Tareas con API y BD

## Alumna: Sofía Trucco

---

## Descripción del proyecto

Este proyecto consiste en el desarrollo de una API REST básica utilizando Flask que permite:
• Registrar usuarios
• Iniciar sesión
• Acceder a una vista de bienvenida

La información se almacena en una base de datos SQLite y las contraseñas se guardan de forma segura mediante hashing.

---

## Tecnologías utilizadas

• Python
• Flask
• SQLite
• Werkzeug (hash de contraseñas)

---

## Estructura del proyecto

• servidor.py
• usuarios.db
• README.md
• capturas/

---

## Repositorio

**Nombre del repositorio:** Trucco-Redes-PFO2

- GitHub: https://github.com/SofiTrucco/Trucco-Redes-PFO2
- GitHub Pages: https://SofiTrucco.github.io/Trucco-Redes-PFO2

---

## Cómo ejecutar el proyecto

1. Abrir la carpeta del proyecto en Visual Studio Code
2. Activar el entorno virtual (si corresponde)
3. Ejecutar:
python servidor.py
4. El servidor se iniciará en:
http://localhost:5000

---

## Endpoints disponibles

### Registro de usuario

**POST /registro**
Ejemplo de request:
{
  "usuario": "sofia",
  "password": "1234"
}

Respuesta:
*Usuario sofia registrado correctamente*

---

### Login

**POST /login**
Ejemplo de request:
{
  "usuario": "sofia",
  "password": "1234"
}

Respuestas posibles:
*Login exitoso. Bienvenido sofia*
o
*Usuario o contraseña incorrectos*

> Nota: se usó "password" en lugar de "contraseña" para evitar problemas de codificación con caracteres especiales.

---

### Página de tareas

**GET /tareas**
Abrir en navegador:
http://localhost:5000/tareas

Devuelve una página HTML con un mensaje de bienvenida.

---

## Pruebas realizadas

Las pruebas se realizaron utilizando PowerShell con el comando:
Invoke-WebRequest

También se verificó la base de datos SQLite para comprobar:
• Creación de usuarios
• Almacenamiento de contraseñas hasheadas

---

## Validaciones implementadas

El sistema incluye validaciones para mejorar la seguridad y la experiencia del usuario:
• Verificación de campos obligatorios (usuario y contraseña)
• Control de usuarios duplicados en el registro
• Mensajes claros para errores de autenticación:
  - Usuario no encontrado
  - Contraseña incorrecta

Además, se utilizan códigos de estado HTTP apropiados (400, 401, 404).

---

## Seguridad

Las contraseñas no se almacenan en texto plano.
Se utiliza hashing mediante Werkzeug, lo que protege la información del usuario.

---

## Base de datos

Archivo:
usuarios.db

Contiene la tabla:
• usuarios (id, usuario, password)

---


## Respuestas conceptuales

### ¿Por qué hashear contraseñas?

El hashing permite proteger las contraseñas evitando almacenarlas en texto plano.
En caso de acceso no autorizado a la base de datos, las contraseñas no pueden ser leídas directamente.

---

### Ventajas de usar SQLite

• No requiere instalación de servidor
• Es liviana y fácil de usar
• Ideal para proyectos pequeños o educativos
• Se integra fácilmente con Python

---

## Notas finales

Este proyecto puede ampliarse agregando funcionalidades como:
• Gestión completa de tareas (crear, editar, eliminar)
• Autenticación más avanzada (tokens)
• Interfaz gráfica para el cliente

> Algunas respuestas de error aparecen acompañadas de mensajes adicionales de PowerShell debido al manejo de códigos HTTP (400, 401), lo cual es esperado en este entorno.