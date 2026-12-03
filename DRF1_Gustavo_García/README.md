# Biblioteca - API Django REST Framework

## Inicio

```bash
python manage.py migrate
python manage.py runserver
```

## Autenticación JWT

Obtener token:

```bash
POST /api/token/
{
  "username": "usuario",
  "password": "contraseña"
}
```

Renovar token:

```bash
POST /api/token/refresh/
{
  "refresh": "<refresh_token>"
}
```

Usar el access token:

```text
Authorization: Bearer <access_token>
```

## Endpoints

| Endpoint | Métodos | Permiso | Respuestas principales |
|---|---|---|---|
| `/biblioteca/autores/` | GET, POST, PUT, PATCH, DELETE | Lectura pública; escritura autenticada | 200, 201, 204, 400, 401, 404 |
| `/biblioteca/libros/` | GET, POST, PUT, PATCH, DELETE | Lectura pública; escritura solo bibliotecarios o staff | 200, 201, 204, 400, 401, 403, 404 |
| `/biblioteca/libros/disponibles/` | GET, POST | Público | 200, 201, 400 |
| `/biblioteca/libros/disponibles-generic/` | GET, POST | Público con permiso global para lectura | 200, 201, 400 |
| `/biblioteca/libros/detalle/<id>/` | GET, PUT, PATCH, DELETE | Público para GET; escritura autenticada | 200, 204, 400, 401, 403, 404 |
| `/biblioteca/resumen/` | GET | Público | 200 |
| `/biblioteca/api/libros/` | GET | Público | 200 |
| `/api/token/` | POST | Público | 200, 401 |
| `/api/token/refresh/` | POST | Público | 200, 401 |

## Paginación

Los listados ViewSet devuelven 5 elementos por página:

```text
GET /biblioteca/libros/?page=2
```

## Filtros y búsqueda

Ejemplos:

```text
GET /biblioteca/libros/?disponible=true
GET /biblioteca/libros/?autor=1
GET /biblioteca/libros/?search=cien
GET /biblioteca/libros/?ordering=-precio
GET /biblioteca/libros/?disponible=true&autor=1&search=garcia&ordering=-fecha_publicacion
GET /biblioteca/autores/?nacionalidad=Colombiana&search=Gabriel&ordering=nombre
```
