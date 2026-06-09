/*
    ================================================================
    IMPLEMENTACIÓN 2 — Servidor web con Node.js (HTTP nativo)
    ================================================================
    Node.js es un programa que permite ejecutar JavaScript FUERA del navegador,
    directamente en tu computadora o en un servidor.

    Normalmente JavaScript solo corre dentro del navegador (como Chrome o Firefox).
    Node.js rompe esa limitación: podés correr JS como si fuera Python o cualquier
    otro lenguaje de programación de escritorio.

    CÓMO EJECUTAR ESTE ARCHIVO:
    1. Abrí una terminal (PowerShell, CMD, etc.)
    2. Navegá hasta la carpeta del proyecto
    3. Escribí:   node servidor.js
    4. Abrí el navegador y entrá a:   http://localhost:3000
    ================================================================
*/


/*
    ============================================================
    PARTE 1: IMPORTAR EL MÓDULO HTTP
    ============================================================
*/

const http = require('http');
/*
    const declara una constante (una variable que no va a cambiar).
    http es el nombre que le damos a esta constante (podría ser cualquier nombre,
    pero "http" es la convención porque describe lo que hace).

    require('http') carga ("importa") el módulo HTTP de Node.js.
    Un módulo es un conjunto de herramientas ya programadas que podemos reutilizar.
    Node.js viene con muchos módulos incorporados: http, fs (archivos), path, etc.
    El módulo 'http' tiene todo lo necesario para crear un servidor web.

    Una vez importado, podemos usar http.createServer(), http.STATUS_CODES, etc.
*/


/*
    ============================================================
    PARTE 2: DEFINIR EL HTML QUE EL SERVIDOR VA A ENVIAR
    ============================================================
    En lugar de leer un archivo .html del disco, lo guardamos directamente
    en una variable de texto. Esto hace el proyecto más simple y auto-contenido.
*/

/*
    NOTA SOBRE TEMPLATE LITERALS:
    El texto HTML de abajo se escribe entre backticks (` `), no entre comillas.
    Eso se llama "template literal". Permite escribir texto en múltiples líneas
    y también insertar valores de variables con ${} dentro del texto.
    Los backticks de apertura y cierre son los límites de esta cadena de texto.
*/
const HTML = `<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sitio Simple - Implementación 2 (Node.js)</title>
    <style>
        /* Mismos estilos CSS que en index.html — ver comentarios allí */
        * { box-sizing: border-box; margin: 0; padding: 0; }

        body {
            font-family: Arial, sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            padding: 20px;
            background-color: white;
            color: black;
            transition: background-color 0.3s ease, color 0.3s ease;
        }

        h1 { margin-bottom: 10px; font-size: 1.8rem; }

        p.subtitle { margin-bottom: 30px; font-size: 0.9rem; opacity: 0.6; }

        input[type="text"] {
            width: 320px;
            padding: 12px 14px;
            font-size: 16px;
            border: 2px solid #aaa;
            border-radius: 6px;
            margin-bottom: 20px;
            outline: none;
            background: inherit;
            color: inherit;
        }

        input[type="text"]:focus { border-color: #555; }

        button {
            padding: 12px 28px;
            font-size: 16px;
            cursor: pointer;
            border: 2px solid #666;
            border-radius: 6px;
            background-color: #e8e8e8;
            color: #333;
        }

        button:hover { background-color: #d0d0d0; }
    </style>
</head>
<body>
    <h1>Sitio Simple</h1>
    <p class="subtitle">Implementación 2 — Servidor Node.js</p>

    <input type="text" id="textInput" placeholder="Escribí tu texto y presioná Enter..." />
    <button id="colorBtn">Cambiar Color</button>

    <script>
        /* Mismo JavaScript que en index.html — ver comentarios allí */
        const colorStates = [
            { background: 'white',     color: 'black' },
            { background: 'black',     color: 'white' },
            { background: 'lightblue', color: 'red'   }
        ];
        let currentState = 0;

        document.getElementById('textInput').addEventListener('keydown', function (e) {
            if (e.key === 'Enter') {
                alert(this.value);
            }
        });

        document.getElementById('colorBtn').addEventListener('click', function () {
            currentState = (currentState + 1) % colorStates.length;
            const { background, color } = colorStates[currentState];
            document.body.style.backgroundColor = background;
            document.body.style.color = color;
        });
    </script>
</body>
</html>`;
/*
    El backtick final ` cierra la template literal.
    El punto y coma ; termina la instrucción const HTML = ...
    En este punto, la variable HTML contiene TODO el texto HTML como una cadena de texto.
*/


/*
    ============================================================
    PARTE 3: CONFIGURAR EL PUERTO
    ============================================================
*/

const PORT = 3000;
/*
    Un PUERTO es como un "canal" de comunicación en red.
    Tu computadora tiene miles de puertos numerados (del 0 al 65535).
    Cuando un programa "escucha" en un puerto, puede recibir conexiones por ese canal.
    El puerto 3000 es muy usado en desarrollo web (es una convención, podría ser otro número).
    http://localhost:3000 significa:
        - localhost: "esta misma computadora"
        - 3000: en el puerto 3000
*/


/*
    ============================================================
    PARTE 4: CREAR EL SERVIDOR
    ============================================================
*/

const server = http.createServer((req, res) => {
    /*
        http.createServer() crea un nuevo servidor HTTP.
        Entre paréntesis le pasamos una FUNCIÓN CALLBACK.
        Una función callback es una función que se ejecuta automáticamente
        cada vez que alguien hace una petición al servidor
        (por ejemplo, cuando el navegador carga la página).

        La función recibe dos parámetros:
            req (request = pedido/solicitud):
                Contiene toda la información de lo que el navegador pidió.
                Por ejemplo: qué URL visitó, qué método usó (GET, POST, etc.),
                qué datos envió, etc.
            res (response = respuesta):
                Es el objeto que usamos para ENVIAR la respuesta al navegador.
                Con res podemos definir el código de estado, los encabezados,
                y el contenido que el navegador va a recibir.

        La flecha => es una "función flecha" (arrow function): una forma más corta
        de escribir function(req, res) { ... }
    */

    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    /*
        res.writeHead() escribe el ENCABEZADO de la respuesta HTTP.
        Los encabezados son metadatos que van antes del contenido real.

        200: es el CÓDIGO DE ESTADO HTTP.
            Los códigos de estado le dicen al navegador si la petición fue exitosa.
            200 = "OK" (todo salió bien, acá está lo que pediste).
            404 = "Not Found" (página no encontrada).
            500 = "Internal Server Error" (error del servidor).

        { 'Content-Type': 'text/html; charset=utf-8' }:
            Es un objeto con los encabezados a enviar.
            Content-Type le dice al navegador QUÉ TIPO de contenido estamos enviando.
            'text/html' = "esto es una página HTML, interpretala como tal".
            charset=utf-8 = "el texto usa codificación UTF-8" (para las tildes y ñ).
            Sin esto, el navegador podría mostrar el HTML como texto plano sin interpretarlo.
    */

    res.end(HTML);
    /*
        res.end() termina la respuesta y envía el contenido al navegador.
        HTML es la variable con todo el texto HTML que definimos arriba.
        El navegador recibirá ese texto, lo interpretará como HTML,
        y mostrará la página web al usuario.
    */
});
/*
    Cierre del http.createServer().
    En este punto, el servidor está CREADO pero todavía no está escuchando conexiones.
*/


/*
    ============================================================
    PARTE 5: PONER EL SERVIDOR A ESCUCHAR
    ============================================================
*/

server.listen(PORT, () => {
    /*
        server.listen() le dice al servidor que empiece a escuchar conexiones.
        PORT es el número de puerto que definimos antes (3000).

        El segundo parámetro es otra función callback:
        se ejecuta UNA SOLA VEZ cuando el servidor ya está listo y escuchando.
        La flecha => es la función flecha que ejecutamos cuando el servidor arranca.
    */

    console.log(`Servidor corriendo en http://localhost:${PORT}`);
    /*
        console.log() imprime un mensaje en la TERMINAL (no en el navegador).
        Es la forma de que el servidor te avise que arrancó correctamente.

        Las comillas invertidas ` ` son template literals.
        ${PORT} dentro de una template literal INSERTA el valor de la variable PORT.
        Entonces ${PORT} se reemplaza por 3000, y el mensaje que aparece es:
        "Servidor corriendo en http://localhost:3000"

        Cuando veas este mensaje en la terminal, significa que el servidor está listo
        y podés abrir el navegador en esa dirección.
    */
});
/*
    A partir de este punto, el servidor está activo.
    Cada vez que alguien visita http://localhost:3000, el servidor
    ejecuta la función callback definida en createServer()
    y envía el HTML al navegador.

    El servidor sigue corriendo hasta que:
    - Presionás Ctrl+C en la terminal para detenerlo, o
    - Cerrás la terminal.
*/
