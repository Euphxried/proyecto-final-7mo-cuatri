import os
import fitz  # PyMuPDF
from flask import Flask, render_template, request, jsonify
from rag.ragcompleto import ModeloRAG
from rag.config import RUTA_PDF

app = Flask(__name__)
rag = ModeloRAG()

# Genera imágenes de cada página del PDF una sola vez al iniciar
CARPETA_PAGINAS = os.path.join("static", "paginas")
os.makedirs(CARPETA_PAGINAS, exist_ok=True)

doc = fitz.open(RUTA_PDF)
for i, pagina in enumerate(doc, start=1):
    ruta_img = os.path.join(CARPETA_PAGINAS, f"pagina_{i}.png")
    if not os.path.exists(ruta_img):
        pix = pagina.get_pixmap(dpi=130)
        pix.save(ruta_img)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/preguntar", methods=["POST"])
def preguntar():
    datos = request.get_json()
    pregunta = datos.get("pregunta", "").strip()

    if not pregunta:
        return jsonify({"error": "Escribe una pregunta válida."}), 400

    # Buscamos con puntaje de similitud para saber si realmente está en el manual
    resultados = rag.indice.similarity_search_with_score(pregunta, k=3)
    
    # Filtramos solo fragmentos con buena similitud
    fragmentos_relevantes = [doc for doc, score in resultados if score > 0.35]
    contexto = "\n\n".join(f.page_content for f in fragmentos_relevantes)

    prompt_hibrido = (
        "Eres un asistente experto en Pump It Up (el videojuego arcade de baile creado por la empresa "
        "surcoreana Andamiro, con plataforma de 5 paneles diagonales y central) y en su editor oficial "
        "de pasos personalizados StepEdit Lite (U.C.S.).\n"
        "Responde siempre en español claro, preciso y sin inventar datos.\n"
        "- Si la pregunta trata sobre StepEdit Lite o U.C.S., basa tu respuesta estrictamente en el contexto del manual.\n"
        "- Si preguntan qué es Pump It Up, explícalo correctamente (arcade de baile surcoreano de Andamiro).\n\n"
        f"Contexto del manual:\n{contexto}\n\n"
        f"Pregunta del usuario: {pregunta}"
    )

    respuesta = rag.modelo.invoke(prompt_hibrido)

    if fragmentos_relevantes:
        paginas = sorted({f.metadata.get("page", 0) + 1 for f in fragmentos_relevantes})
        imagenes = [f"/static/paginas/pagina_{p}.png" for p in paginas]
    else:
        paginas = []
        imagenes = []

    return jsonify({
        "respuesta": respuesta.content,
        "fuentes": paginas,
        "imagenes": imagenes
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)