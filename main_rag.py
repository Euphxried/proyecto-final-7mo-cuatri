from menus.menu_rag import MenuRag
from rag.SinRag import SinRag
from rag.cargar_documento import CargarDocumento
from rag.dividir_chunks import DividirChunks

def main():
    menu = MenuRag(rag=None)  # You can pass your RAG object here if needed
    while True:
        menu.display_menu()
        choice = input("Enter your choice: ")
        if choice == '1':
            sin_rag = SinRag()
            sin_rag.preguntar("")
        if choice == '2':
            cargador = CargarDocumento()
            cargador.cargar()
        if choice == '3':
            divisor = DividirChunks()
            divisor.dividir()
        if choice == '4':
            from rag.embedddings import ComparadorEmbeddings
            comparador = ComparadorEmbeddings()
            comparador.comparar()
        if choice == '5':
            from rag.buscar import iniciar_busqueda
            iniciar_busqueda()
        if choice == '6':
            from rag.ragcompleto import ModeloRAG
            rag = ModeloRAG()
            rag.generar_respuesta()
        if choice == '0':
            print("Fin del programa")
            break
       

if __name__ == "__main__":
    main()