"""
PASO 0 - El problema: el modelo no conoce tus documentos.

El modelo aprendió de textos públicos hasta cierta fecha. No ha visto el
reglamento del laboratorio, así que no puede responder sobre él.

Qué observar:
    El modelo inventará una respuesta que suena convincente, o dirá que no
    lo sabe. En ningún caso responde con lo que dice el documento
    (la respuesta correcta es: tres días hábiles, renovable una vez).

Ese es el problema que resuelve RAG (Retrieval-Augmented Generation):
buscar la información relevante en tus documentos y dársela al modelo
junto con la pregunta.
"""
from langchain_ollama import ChatOllama
from rag.config import MODELO_CHAT
class SinRag:
    def __init__(self):
        self.modelo = ChatOllama(model=MODELO_CHAT,temperature=0.0)  # temperatura baja para respuestas más deterministas

    def preguntar(self, pregunta):
        """
        Pregunta al modelo sin usar RAG.
        """
        pregunta = "¿Cómo puedo dividir un beat entre varias partes para adaptarse a la música? responde en español"

        print("Pregunta:", pregunta)
        respuesta = self.modelo.invoke(pregunta)
        print("\nRespuesta del modelo SIN acceso al documento:\n")
        print(respuesta.content)