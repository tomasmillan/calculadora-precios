const API_URL = location.protocol === 'file:' ? 'http://127.0.0.1:8000' : '';

const form = document.getElementById('form-precio');
const estado = document.getElementById('estado');
const seccionResultado = document.getElementById('resultado');
const btnOpinion = document.getElementById('btn-opinion');
const opinion = document.getElementById('opinion');
const tabla = document.getElementById('tabla-productos');
document.getElementById('anio').textContent = new Date().getFullYear();

let ultimoResultado = null;

const pesos = (numero) =>
    numero.toLocaleString('es-AR', { style: 'currency', currency: 'ARS' });

const leerNumero = (id) => Number(document.getElementById(id).value);

form.addEventListener('submit', async (evento) => {
    evento.preventDefault();

    const datos = {
        producto: document.getElementById('producto').value.trim(),
        costo_dropi: leerNumero('costo_dropi'),
        envio: leerNumero('envio'),
        publicidad: leerNumero('publicidad'),
        fulfillment: leerNumero('fulfillment'),
        comision_tn: leerNumero('comision_tn'),
        comision_mp: leerNumero('comision_mp'),
        margen: leerNumero('margen'),
        tipo_margen: document.getElementById('tipo_margen').value,
    };

    estado.textContent = 'Calculando...';
    opinion.textContent = '';

    try {
        const respuesta = await fetch(`${API_URL}/calcular`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(datos),
        });
        const resultado = await respuesta.json();

        if (!respuesta.ok) {
            throw new Error(typeof resultado.detail === 'string' ? resultado.detail : 'Revisá los datos');
        }

        mostrarResultado(resultado);
        agregarAlHistorial(resultado);
        ultimoResultado = resultado;
        estado.textContent = '';
    } catch (error) {
        estado.textContent = `Error: ${error.message}`;
    }
});

function mostrarResultado(r) {
    document.getElementById('res-producto').textContent = r.producto;
    document.getElementById('res-precio').textContent = pesos(r.precio);
    document.getElementById('res-costos').textContent = pesos(r.costos);
    document.getElementById('res-comisiones').textContent = pesos(r.comisiones);
    document.getElementById('res-ganancia').textContent = pesos(r.ganancia);
    document.getElementById('res-margen').textContent = `${r.margen_real}%`;
    seccionResultado.hidden = false;
}

function agregarAlHistorial(r) {
    const fila = document.createElement('tr');
    [r.producto, pesos(r.precio), pesos(r.ganancia), `${r.margen_real}%`].forEach((valor) => {
        const celda = document.createElement('td');
        celda.textContent = valor;
        fila.appendChild(celda);
    });
    tabla.prepend(fila);
}

btnOpinion.addEventListener('click', async () => {
    if (!ultimoResultado) return;

    btnOpinion.disabled = true;
    opinion.textContent = 'Consultando a la IA...';

    try {
        const respuesta = await fetch(`${API_URL}/opinion`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                producto: ultimoResultado.producto,
                precio: ultimoResultado.precio,
                margen_real: ultimoResultado.margen_real,
            }),
            signal: AbortSignal.timeout(40000),
        });
        const datos = await respuesta.json();

        if (!respuesta.ok) {
            throw new Error(typeof datos.detail === 'string' ? datos.detail : 'No se pudo consultar');
        }

                opinion.innerHTML = '';
        datos.opinion
            .split('\n')
            .map((linea) => linea.replace(/^[-•*]\s*/, '').trim())
            .filter((linea) => linea)
            .forEach((linea) => {
                const li = document.createElement('li');
                li.textContent = linea;
                opinion.appendChild(li);
            });
    } catch (error) {
        opinion.textContent = `Error: ${error.message}`;
    } finally {
        btnOpinion.disabled = false;
    }
});
