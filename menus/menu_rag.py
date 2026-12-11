from rag.SinRag import SinRag
class MenuRag(object):
        def __init__(self,rag):
            self.rag=rag
        def display_menu(self):
            print("=== Menú RAG ===")
            print("1. Modelo sin conocimiento de tus documentos")
            print("2. Cargar documentos")
            print("3. Dividir documentos en fragmentos")
            print("4. Embeddings: convertir texto en números")
            print("5. Almacén vectorial y búsqueda semántica")
            print("6. RAG completo: recuperar y generar")
            print("0. Salir")
