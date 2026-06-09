# Sitio Simple — Seminario de Actualización

Sitio web simple con tres implementaciones que incluye:
- Caja de texto que muestra una alerta al presionar **Enter**
- Botón que alterna el color de fondo/texto del cuerpo entre tres estados

---

## Funcionalidades

| Feature | Comportamiento |
|---|---|
| Caja de texto | Al presionar `Enter`, muestra una ventana emergente (`alert`) con el texto ingresado |
| Botón "Cambiar Color" | Cicla entre: blanco/negro → negro/blanco → celeste/rojo |

---

## Implementación 1 — HTML + JavaScript puro

**Archivo:** `index.html`

Abrí el archivo directamente en el navegador (doble clic o arrastrar).  
No requiere ningún servidor ni dependencia externa.

---

## Implementación 2 — Servidor Node.js

**Archivo:** `servidor.js`

**Requisitos:** Node.js instalado.

```bash
node servidor.js
```

Luego abrí: [http://localhost:3000](http://localhost:3000)

---

## Implementación 3 — Servidor Python

**Archivo:** `servidor.py`

**Requisitos:** Python 3 instalado.

```bash
python servidor.py
```

Luego abrí: [http://localhost:5000](http://localhost:5000)

---

## Cómo funciona

### Alerta con Enter
Se escucha el evento `keydown` sobre el `<input>`. Cuando `e.key === 'Enter'` se llama `alert(this.value)` mostrando el contenido de la caja.

### Cambio de colores
Se define un array con los tres estados de color. Al hacer click en el botón se avanza al siguiente estado usando `(currentState + 1) % 3` y se aplican las propiedades `backgroundColor` y `color` sobre `document.body`.

### Servidores
Tanto `servidor.js` (http nativo de Node) como `servidor.py` (http.server de Python) responden a cualquier petición GET devolviendo el mismo HTML/JS embebido.
