"""
================================================================
IMPLEMENTACIÓN 3 — Servidor web con Python (http.server nativo)
================================================================
Python es un lenguaje de programación muy popular, conocido por
su sintaxis clara y legible.

En Python, los comentarios de una sola línea empiezan con #
Los comentarios de varias líneas se encierran entre triple comilla: \"\"\" ... \"\"\"

CÓMO EJECUTAR ESTE ARCHIVO:
1. Abrí una terminal (PowerShell, CMD, etc.)
2. Navegá hasta la carpeta del proyecto
3. Escribí:   python servidor.py
4. Abrí el navegador y entrá a:   http://localhost:5000
================================================================
"""


# ============================================================
# PARTE 1: IMPORTAR LAS HERRAMIENTAS NECESARIAS
# ============================================================

from http.server import HTTPServer, BaseHTTPRequestHandler
# "from ... import ..." es la forma de importar herramientas en Python.
# http.server es un MÓDULO incluido en Python (no hay que instalar nada).
# Un módulo es como una caja de herramientas ya programadas que podemos usar.
# De ese módulo importamos DOS herramientas:
#
#   HTTPServer:
#       Es la clase que crea y gestiona el servidor web.
#       Una "clase" es como un molde o plantilla para crear objetos.
#       HTTPServer se encarga de escuchar conexiones entrantes.
#
#   BaseHTTPRequestHandler:
#       Es la clase base que define cómo responder a los pedidos HTTP.
#       Nosotros vamos a "heredar" de ella para personalizar las respuestas.
#       "Heredar" significa tomar todo lo que ya tiene y agregarle cosas nuevas.


# ============================================================
# PARTE 2: DEFINIR EL HTML QUE EL SERVIDOR VA A ENVIAR
# ============================================================

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sitio Simple - Implementación 3 (Python)</title>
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
    <p class="subtitle">Implementación 3 — Servidor Python</p>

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
</html>"""
# Las triple comillas """ abren y cierran una cadena de texto de múltiples líneas.
# Igual que los backticks en JavaScript, permiten escribir texto en varias líneas.
# Todo el texto entre las """ del principio y las """ del final es el HTML.
# En Python, las variables se asignan simplemente con: NOMBRE = valor
# No necesitamos escribir "const" ni "let" como en JavaScript.


# ============================================================
# PARTE 3: CREAR LA CLASE QUE MANEJA LOS PEDIDOS HTTP
# ============================================================

class Handler(BaseHTTPRequestHandler):
    # "class" define una nueva CLASE en Python.
    # Una clase es como un molde para crear objetos con propiedades y comportamientos.
    # Handler es el nombre que elegimos (podría ser cualquier nombre).
    # (BaseHTTPRequestHandler) significa que Handler HEREDA de BaseHTTPRequestHandler.
    # Herencia = nuestra clase toma todo lo que ya tiene BaseHTTPRequestHandler
    #            y le agrega o modifica comportamientos específicos.
    # En este caso, BaseHTTPRequestHandler ya sabe cómo manejar conexiones HTTP;
    # nosotros solo definimos QUÉ responder.

    def do_GET(self):
        # "def" define una FUNCIÓN (en Python, las funciones dentro de clases
        # se llaman "métodos").
        # do_GET es el nombre del método. BaseHTTPRequestHandler lo busca
        # automáticamente cuando llega un pedido de tipo GET.
        # GET es el método HTTP que usa el navegador para PEDIR una página.
        # Cuando alguien visita http://localhost:5000, el navegador hace
        # un pedido GET, y Python ejecuta automáticamente este método.
        #
        # self es una referencia al objeto actual (la instancia de Handler).
        # En Python, todos los métodos de una clase deben recibir "self"
        # como primer parámetro. Es la forma de acceder a los datos del objeto.

        self.send_response(200)
        # send_response() envía el código de estado HTTP al navegador.
        # 200 = "OK" (todo salió bien, la página existe).
        # self. indica que es un método heredado de BaseHTTPRequestHandler.

        self.send_header('Content-Type', 'text/html; charset=utf-8')
        # send_header() envía un encabezado HTTP al navegador.
        # Los encabezados son información adicional sobre la respuesta.
        # 'Content-Type' le dice al navegador QUÉ tipo de contenido estamos enviando.
        # 'text/html' = "es una página HTML, interpretalá como tal".
        # 'charset=utf-8' = "el texto usa UTF-8" (para tildes y ñ).

        self.end_headers()
        # end_headers() le indica al servidor que terminamos de enviar encabezados.
        # A partir de aquí viene el contenido real (el HTML).
        # En el protocolo HTTP, siempre hay una línea en blanco entre los
        # encabezados y el contenido; end_headers() pone esa línea en blanco.

        self.wfile.write(HTML.encode('utf-8'))
        # self.wfile es el "archivo de escritura" de la conexión: es el canal
        # por donde enviamos datos al navegador.
        # .write() escribe datos en ese canal.
        # HTML es nuestra variable con el texto HTML.
        # .encode('utf-8') convierte el texto a BYTES.
        # Los datos en red se envían como bytes (números del 0 al 255),
        # no como texto. encode() hace esa conversión.
        # 'utf-8' es el sistema de codificación que usamos (el mismo que declaramos
        # en el encabezado Content-Type).

    def log_message(self, format, *args):
        # Este método SOBREESCRIBE el método original de BaseHTTPRequestHandler.
        # "Sobreescribir" = reemplazar un comportamiento heredado por uno propio.
        # El método original imprime mensajes de log en un formato muy verbose.
        # Nosotros lo reemplazamos con uno más legible.
        #
        # format y *args son los parámetros del mensaje de log original.
        # El asterisco * en *args significa "cantidad variable de argumentos":
        # acepta cualquier número de parámetros adicionales.

        print(f'[{self.address_string()}] {format % args}')
        # print() muestra texto en la terminal.
        # f'...' es un "f-string" (format string): permite insertar expresiones
        # Python dentro de un texto usando llaves {}.
        # self.address_string() devuelve la dirección IP del cliente que hizo el pedido.
        # format % args inserta los valores de args dentro del texto format.
        # Resultado: algo como "[127.0.0.1] GET / HTTP/1.1" en la terminal.


# ============================================================
# PARTE 4: INICIAR EL SERVIDOR
# ============================================================

if __name__ == '__main__':
    # Esta condición es MUY importante en Python.
    # __name__ es una variable especial que Python define automáticamente.
    # Cuando ejecutás un archivo directamente (python servidor.py),
    # Python pone __name__ = '__main__'.
    # Si otro archivo importara este archivo como módulo, __name__
    # tendría otro valor y este bloque NO se ejecutaría.
    # Es una convención para separar el código que "arranca" el programa
    # del código que define herramientas reutilizables.
    # En resumen: el código dentro de este if solo corre cuando
    # ejecutás directamente "python servidor.py".

    PORT = 5000
    # PORT es una variable que guarda el número de puerto.
    # 5000 es el puerto donde nuestro servidor va a escuchar.
    # En Python, las variables en MAYÚSCULAS son una convención para
    # indicar que son constantes (valores que no deberían cambiar).
    # http://localhost:5000 = "esta computadora, puerto 5000".

    server = HTTPServer(('', PORT), Handler)
    # HTTPServer() crea el servidor web. Recibe dos argumentos:
    #
    # ('', PORT):
    #   Es una TUPLA con la dirección y el puerto donde escuchar.
    #   Una tupla es una lista de valores entre paréntesis.
    #   '' (cadena vacía) significa "escuchar en todas las interfaces de red".
    #   Una interfaz de red es una conexión de red (WiFi, cable, etc.).
    #   Escuchar en todas significa que cualquier conexión puede acceder,
    #   no solo desde localhost. Para solo localhost usaríamos 'localhost'.
    #   PORT es el número 5000 que definimos arriba.
    #
    # Handler:
    #   Es la clase que creamos arriba, que define cómo responder a los pedidos.
    #   HTTPServer la usa para crear una nueva instancia de Handler
    #   cada vez que llega una conexión.

    print(f'Servidor corriendo en http://localhost:{PORT}')
    # Muestra en la terminal que el servidor arrancó.
    # f'...' con {PORT} inserta el valor de PORT (5000) en el mensaje.
    # El mensaje que aparece es: "Servidor corriendo en http://localhost:5000"

    server.serve_forever()
    # serve_forever() pone el servidor a escuchar conexiones indefinidamente.
    # "Forever" = para siempre. El servidor queda corriendo hasta que:
    #   - Presionás Ctrl+C en la terminal (eso genera una excepción KeyboardInterrupt
    #     que detiene el programa).
    #   - Cerrás la terminal.
    # Cada vez que llega una conexión, Python crea una instancia de Handler,
    # llama a do_GET(), y envía el HTML al navegador.
