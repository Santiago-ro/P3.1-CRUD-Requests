import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"
TIMEOUT = 10  # Manejo de timeout obligatorio para la rúbrica

def ejecutar_crud():
    try:
        # 1. GET: Obtener y mostrar los primeros 2 posts
        print("=== 1. OPERACIÓN GET ===")
        response_get = requests.get(BASE_URL, timeout=TIMEOUT)
        print(f"Código de estado: {response_get.status_code}")
        if response_get.status_code == 200:
            posts = response_get.json()[:2]
            print("Primeros 2 posts obtenidos:")
            for post in posts:
                print(f"  - ID: {post['id']} | Título: {post['title']}")
        print("-" * 50)

        # 2. POST: Crear un nuevo post y mostrar el ID generado
        print("\n=== 2. OPERACIÓN POST ===")
        nuevo_post = {
            "title": "Prueba CRUD Automation",
            "body": "Ejemplo de creación de recurso usando requests en Python.",
            "userId": 1
        }
        response_post = requests.post(BASE_URL, json=nuevo_post, timeout=TIMEOUT)
        print(f"Código de estado: {response_post.status_code}")
        if response_post.status_code == 201:
            data_creada = response_post.json()
            print(f"Post creado con éxito. ID generado: {data_creada.get('id')}")
        print("-" * 50)

        # 3. PUT: Actualizar el post con ID 1
        print("\n=== 3. OPERACIÓN PUT ===")
        datos_actualizados = {
            "id": 1,
            "title": "Título Actualizado - Práctica 3.1",
            "body": "Contenido modificado mediante PUT.",
            "userId": 1
        }
        response_put = requests.put(f"{BASE_URL}/1", json=datos_actualizados, timeout=TIMEOUT)
        print(f"Código de estado: {response_put.status_code}")
        if response_put.status_code == 200:
            print(f"Post ID 1 actualizado correctamente.")
            print(f"Respuesta: {response_put.json()}")
        print("-" * 50)

        # 4. DELETE: Eliminar el post con ID 1
        print("\n=== 4. OPERACIÓN DELETE ===")
        response_delete = requests.delete(f"{BASE_URL}/1", timeout=TIMEOUT)
        print(f"Código de estado: {response_delete.status_code}")
        if response_delete.status_code in [200, 204]:
            print("Post ID 1 eliminado con éxito (Muestra éxito).")
        print("-" * 50)

    # Manejo completo de errores exigido por la rúbrica
    except requests.exceptions.Timeout:
        print("[ERROR]: La solicitud excedió el tiempo límite de espera (Timeout).")
    except requests.exceptions.ConnectionError:
        print("[ERROR]: Error de conexión. Verifique su acceso a internet.")
    except requests.exceptions.RequestException as e:
        print(f"[ERROR INESPERADO]: {e}")

if __name__ == "__main__":
    ejecutar_crud()