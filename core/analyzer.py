def extraer_geometria(page):
    """Extrae rectángulos, líneas y texto de una página específica."""
    alto = page.height
    elementos = {"rects": [], "lines": [], "text": page.extract_words()}

    # Procesar Rectángulos (cuadros de verificación y tablas)
    for r in page.rects:
        elementos["rects"].append(
            {"x": r["x0"], "y": alto - r["y1"], "w": r["width"], "h": r["height"]}
        )

    # Procesar Líneas (divisiones de secciones)
    for line in page.lines:
        elementos["lines"].append(
            {
                "x0": line["x0"],
                "y0": alto - line["y0"],
                "x1": line["x1"],
                "y1": alto - line["y1"],
            }
        )

    return elementos
