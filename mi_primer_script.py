import requests
from bs4 import BeautifulSoup

# URL de una página web de pruebas diseñada para practicar scraping
url = "http://books.toscrape.com/"

print(f"Conectando a {url}...")
respuesta = requests.get(url)

# Verificamos si la conexión fue exitosa (código 200)
if respuesta.status_code == 200:
    print("¡Conexión exitosa! Analizando los datos...\n")
    
    # Parseamos el contenido HTML con BeautifulSoup
    sopa = BeautifulSoup(respuesta.text, 'html.parser')
    
    # Buscamos todos los elementos HTML que contienen los libros
    # En esta página, cada libro está dentro de una etiqueta <article class="product_pod">
    libros = sopa.find_all('article', class_='product_pod')
    
    print(f"Se encontraron {len(libros)} libros en la página principal:\n")
    
    # Recorremos cada libro para extraer su título y precio
    for i, libro in enumerate(libros, start=1):
        # El título está dentro de una etiqueta <a> dentro de un <h3>
        titulo = libro.find('h3').find('a')['title']
        
        # El precio está dentro de un párrafo con clase 'price_color'
        precio = libro.find('p', class_='price_color').text
        
        print(f"{i}. Título: {titulo} | Precio: {precio}")
else:
    print(f"Error al conectar: Código {respuesta.status_code}")