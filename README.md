 # DevQuotes - Generador de Frases Full-Stack 🚀

Aplicación web Full-Stack interactiva que consume una API de desarrollo propio para mostrar frases célebres de la ingeniería de software y buenas prácticas de programación de manera bilingüe.

## 🛠️ Tecnologías Utilizadas

* **Backend:** Python 3 con **FastAPI** (Estructurado con tipado estricto mediante Pydantic).
* **Servidor ASGI:** Uvicorn (con recarga automática en desarrollo).
* **Frontend:** HTML5, CSS3 vanilla (con diseño responsivo y gradientes modernos) y JavaScript asíncrono (**Fetch API con async/await**).
* **Gestión de Datos:** Arquitectura CORS habilitada para permitir la comunicación modular entre el origen del cliente y el servidor.

---

## 📌 Características Principales

* **Formato Bilingüe:** Despliega la frase original destacada en inglés y su traducción precisa al español en un formato sutil.
* **Algoritmo Anti-Duplicados:** El Backend cuenta con un control de flujo en memoria que evita que la misma frase se repita de forma consecutiva al hacer clic.
* **Manejo de Estados Visuales (UX):** El botón de acción se deshabilita y cambia su estado a modo de carga (*"Buscando frase..."*) automáticamente mientras la petición HTTP está viajando.

---

## ⚙️ Instalación y Despliegue

### 1. Clonar el proyecto y preparar el entorno
Asegúrate de clonar el repositorio o situarte en la carpeta raíz del proyecto `generador-frases/`.

### 2. Levantar el Backend (FastAPI)
Abre tu terminal, activa tu entorno virtual e inicia el servidor de desarrollo:

```bash
# Entrar a la carpeta del servidor
cd backend

# Activar el entorno virtual (Ejemplo en Git Bash)
source ../env/Scripts/activate

# Iniciar Uvicorn
uvicorn main:app --reload



Plaintext
generador-frases/
├── env/                  # Entorno virtual de Python
├── backend/
│   └── main.py           # Servidor FastAPI, lógica anti-duplicados y banco de datos
├── frontend/
│   ├── index.html        # Interfaz de usuario estructurada y estilos
│   └── script.js         # Lógica de consumo asíncrono de la API
└── README.md             # Documentación técnica del sistema