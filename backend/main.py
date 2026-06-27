import random
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Random Phrase API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Frase(BaseModel):
    id: int
    texto_en: str
    texto_es: str
    autor: str

BANCO_FRASES = [
    {
        "id": 1, 
        "texto_en": "Automating mess is just faster mess.", 
        "texto_es": "Automatizar el desorden solo lo hace un desorden más rápido.",
        "autor": "Andrew Hunt"
    },
    {
        "id": 2, 
        "texto_en": "Talk is cheap. Show me the code.", 
        "texto_es": "Hablar es fácil. Muéstrame el código.",
        "autor": "Linus Torvalds"
    },
    {
        "id": 3, 
        "texto_en": "Make it work, make it right, make it fast.", 
        "texto_es": "Haz que funcione, hazlo bien, hazlo rápido.",
        "autor": "Kent Beck"
    },
    {
        "id": 4, 
        "texto_en": "Simplicity is the soul of efficiency.", 
        "texto_es": "La simplicidad es el alma de la eficiencia.",
        "autor": "Austin Freeman"
    },
    {
        "id": 5, 
        "texto_en": "Before software can be reusable it first has to be usable.", 
        "texto_es": "Antes de que el software pueda ser reutilizable, primero tiene que ser utilizable.",
        "autor": "Ralph Johnson"
    },
    {
        "id": 6, 
        "texto_en": "Clear is better than clever.", 
        "texto_es": "Claro es mejor que astuto o complejo.",
        "autor": "Zen of Python"
    },
    {
        "id": 7, 
        "texto_en": "Code is like humor. When you have to explain it, it’s bad.", 
        "texto_es": "El código es como el humor. Cuando tienes que explicarlo, es malo.",
        "autor": "Cory House"
    },
    {
        "id": 8, 
        "texto_en": "Fix the cause, not the symptom.", 
        "texto_es": "Corrige la causa, no el síntoma.",
        "autor": "Steve Maguire"
    },
    {
        "id": 9, 
        "texto_en": "Optimism is an occupational hazard of programming: feedback is the treatment.", 
        "texto_es": "El optimismo es un riesgo ocupacional de la programación; el feedback es el tratamiento.",
        "autor": "Kent Beck"
    },
    {
        "id": 10, 
        "texto_en": "First, solve the problem. Then, write the code.", 
        "texto_es": "Primero, resuelve el problema. Luego, escribe el código.",
        "autor": "John Johnson"
    }
]

# Variable global en memoria para rastrear el ID de la última frase servida
ultimo_id_enviado = None

@app.get("/api/frase", response_model=Frase)
def obtener_frase_aleatoria():
    """Selecciona una frase al azar asegurando que no se repita consecutivamente."""
    global ultimo_id_enviado
    
    # Si por alguna razón solo hubiera una frase en la lista, rompemos el bucle para evitar un ciclo infinito
    if len(BANCO_FRASES) <= 1:
        return random.choice(BANCO_FRASES)
        
    frase_elegida = random.choice(BANCO_FRASES)
    
    # Bucle de control: si sale el mismo ID que la vez anterior, vuelve a elegir hasta que sea diferente
    while frase_elegida["id"] == ultimo_id_enviado:
        frase_elegida = random.choice(BANCO_FRASES)
        
    # Actualizamos el registro con el ID de la frase que vamos a despachar ahora
    ultimo_id_enviado = frase_elegida["id"]
    
    return frase_elegida