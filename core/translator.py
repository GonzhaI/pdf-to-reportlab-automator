def generar_bloque_reportlab(elementos, ancho, alto):
    """Crea el string de código Python para ReportLab."""
    code = [
        "from reportlab.pdfgen import canvas",
        "from reportlab.lib.pagesizes import letter\n",
        "def exportar_plantilla(output_path):",
        f"    c = canvas.Canvas(output_path, pagesize=({ancho}, {alto}))",
    ]

    # Añadir Rectángulos
    code.append("\n    # --- Cuadros y Tablas ---")
    for r in elementos["rects"]:
        code.append(
            f"    c.rect({r['x']:.2f}, {r['y']:.2f}, {r['w']:.2f}, {r['h']:.2f})"
        )

    # Añadir Líneas
    code.append("\n    # --- Líneas Divisorias ---")
    for line in elementos["lines"]:
        code.append(
            f"    c.line({line['x0']:.2f}, {line['y0']:.2f}, {line['x1']:.2f}, {line['y1']:.2f})"
        )

    # Añadir Texto
    code.append("\n    # --- Contenido de Texto ---")
    for t in elementos["text"]:
        y_rl = alto - t["bottom"]
        # Escapar comillas simples en el texto para evitar errores de sintaxis
        txt = t["text"].replace("'", "\\'")
        code.append(f"    c.drawString({t['x0']:.2f}, {y_rl:.2f}, '{txt}')")

    code.append("\n    c.save()\n")
    code.append("\nexportar_plantilla('resultado.pdf')")
    return "\n".join(code)
