from django.test import TestCase
from django.urls import reverse

from .models import Autor, Libro


class BibliotecaModelAndApiTests(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(nombre='Gabriel García Márquez', nacionalidad='Colombiana')
        self.libro = Libro.objects.create(
            titulo='Cien años de soledad',
            autor=self.autor,
            precio='25000.00',
            disponible=True,
        )

    def test_model_string_representations(self):
        self.assertEqual(str(self.autor), 'Gabriel García Márquez')
        self.assertEqual(str(self.libro), 'Cien años de soledad')

    def test_resumen_endpoint(self):
        response = self.client.get(reverse('resumen'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '1 libros')

    def test_api_libros_endpoint(self):
        response = self.client.get('/biblioteca/api/libros/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]['titulo'], 'Cien años de soledad')
        self.assertEqual(response.json()[0]['autor_nombre'], 'Gabriel García Márquez')

    def test_api_autores_endpoint(self):
        response = self.client.get('/biblioteca/autores/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['results'][0]['nombre'], 'Gabriel García Márquez')

    def test_libros_endpoint_requires_authentication_for_writes(self):
        response = self.client.post('/biblioteca/libros/', {
            'titulo': 'Libro nuevo',
            'autor': self.autor.id,
            'precio': '30000',
            'disponible': True,
        })
        self.assertEqual(response.status_code, 401)

    def test_libros_endpoint_allows_public_read(self):
        response = self.client.get('/biblioteca/libros/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('results', response.json())
