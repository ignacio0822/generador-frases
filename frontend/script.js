// Capturamos los elementos de la interfaz usando el DOM
const quoteEn = document.getElementById('quote-en');
const quoteEs = document.getElementById('quote-es');
const quoteAuthor = document.getElementById('quote-author');
const errorMessage = document.getElementById('error-message');
const btnGenerate = document.getElementById('btn-generate');

const API_URL = 'http://127.0.0.1:8000/api/frase';

async function obtenerNuevaFrase() {
    // 1. VALOR AGREGADO: Bloquear el botón y cambiar su diseño para evitar doble click
    btnGenerate.disabled = true;
    btnGenerate.textContent = 'Buscando frase...';
    btnGenerate.style.backgroundColor = '#7f8c8d'; // Color gris de carga
    
    errorMessage.style.display = 'none';
    quoteEn.style.opacity = '0.3';
    quoteEs.style.opacity = '0.3';
    
    try {
        const respuesta = await fetch(API_URL);
        
        if (!respuesta.ok) {
            throw new Error(`Error en la petición: ${respuesta.status}`);
        }
        
        const datos = await respuesta.json();
        
        quoteEn.textContent = `"${datos.texto_en}"`;
        quoteEs.textContent = `(${datos.texto_es})`;
        quoteAuthor.textContent = `- ${datos.autor}`;
        
    } catch (error) {
        console.error('Error al consumir la API:', error);
        quoteEn.textContent = '';
        quoteEs.textContent = '';
        quoteAuthor.textContent = '';
        errorMessage.style.display = 'block';
    } finally {
        // 2. RESTAURAR ESTADO: Devolver el botón a su estado original pase lo que pase
        quoteEn.style.opacity = '1';
        quoteEs.style.opacity = '1';
        
        btnGenerate.disabled = false;
        btnGenerate.textContent = 'Generar Frase';
        btnGenerate.style.backgroundColor = '#3498db'; // Color azul original
    }
}

btnGenerate.addEventListener('click', obtenerNuevaFrase);