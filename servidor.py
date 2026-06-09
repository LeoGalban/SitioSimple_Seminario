"""
Implementación 3 — Servidor web con Python (http.server nativo)
Ejecutar: python servidor.py
Abrir en:  http://localhost:5000
"""

from http.server import HTTPServer, BaseHTTPRequestHandler

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sitio Simple - Implementación 3 (Python)</title>
    <style>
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


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(HTML.encode('utf-8'))

    def log_message(self, format, *args):
        print(f"[{self.address_string()}] {format % args}")


if __name__ == '__main__':
    PORT = 5000
    server = HTTPServer(('', PORT), Handler)
    print(f'Servidor corriendo en http://localhost:{PORT}')
    server.serve_forever()
