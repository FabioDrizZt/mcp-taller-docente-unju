import docx
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
import re
import os
import sys

# Configuración general conforme a las Directrices para Autores de la Revista DIFUSIONES:
# - Página A4 (21.0 x 29.7 cm)
# - Márgenes: superior e inferior 2.5 cm; izquierdo y derecho 3.0 cm (ancho útil = 15.0 cm)
# - Fuente: Times New Roman, 12 pt, interlineado sencillo, sin sangrías especiales
# - Títulos principales: negrita, mayúscula, centrados
# - Subtítulos: negrita, minúscula, alineados a la izquierda
# - Tablas y Figuras: formato APA 7ª edición, numeración arábiga consecutiva y mención de fuente

doc = docx.Document()

# Anonimización estricta de metadatos internos del archivo Word (evaluación a doble ciego)
doc.core_properties.author = ""
doc.core_properties.last_modified_by = ""
doc.core_properties.comments = ""
doc.core_properties.keywords = ""
doc.core_properties.subject = ""
doc.core_properties.title = "Artículo Técnico - DIFUSIONES"

section = doc.sections[0]
section.page_width = Cm(21.0)
section.page_height = Cm(29.7)
section.top_margin = Cm(2.5)
section.bottom_margin = Cm(2.5)
section.left_margin = Cm(3.0)
section.right_margin = Cm(3.0)

style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(12)
style.font.color.rgb = RGBColor(0, 0, 0)
style.paragraph_format.line_spacing = 1.0
style.paragraph_format.space_after = Pt(1.5)
style.paragraph_format.space_before = Pt(0)
style.paragraph_format.first_line_indent = Cm(0)
style.paragraph_format.left_indent = Cm(0)

for h_name in ('Heading 1', 'Heading 2'):
    h_style = doc.styles[h_name]
    h_style.font.name = 'Times New Roman'
    h_style.font.size = Pt(12)
    h_style.font.bold = True
    h_style.font.color.rgb = RGBColor(0, 0, 0)
    h_style.paragraph_format.line_spacing = 1.0

script_dir = os.path.dirname(os.path.abspath(__file__))
md_path = os.path.join(script_dir, sys.argv[1] if len(sys.argv) > 1 else 'articulo_tecnico_sin_participantes.md')
fig_path = os.path.join(script_dir, 'Figura_1_Arquitectura_MCP_HITL.png')
out_docx = os.path.join(script_dir, sys.argv[2] if len(sys.argv) > 2 else 'articulo_tecnico_sin_participantes.docx')

with open(md_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()


def set_cell_borders(cell, top=None, bottom=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="{top if top else "none"}" w:sz="6" w:space="0" w:color="000000"/>'
        f'<w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        f'<w:bottom w:val="{bottom if bottom else "none"}" w:sz="6" w:space="0" w:color="000000"/>'
        f'<w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)


def set_cell_margins(cell, top=55, bottom=55, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_table_widths(table, col_widths_cm):
    table.autofit = False
    tblPr = table._tbl.tblPr
    tblLayout = parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>')
    tblPr.append(tblLayout)
    total_w = int(sum(col_widths_cm) * 567)
    tblW = parse_xml(f'<w:tblW {nsdecls("w")} w:w="{total_w}" w:type="dxa"/>')
    tblPr.append(tblW)
    for row in table.rows:
        for idx, width_cm in enumerate(col_widths_cm):
            cell = row.cells[idx]
            cell.width = Cm(width_cm)
            tcPr = cell._tc.get_or_add_tcPr()
            tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{int(width_cm * 567)}" w:type="dxa"/>')
            tcPr.append(tcW)


def add_inline_tokens(paragraph, text, base_font_size=12, bold=False, italic=False):
    """Analizador recursivo de formato Markdown en línea: enlaces, negrita (con cursiva anidada), cursiva y código."""
    # Limpiar enlaces Markdown [texto](url) -> texto (url) si difieren, o solo url si son equivalentes
    def replace_md_link(m):
        label, url = m.group(1).strip(), m.group(2).strip()
        if label.rstrip('/') in url or url.rstrip('/').endswith(label.rstrip('/')):
            return url
        return f"{label} ({url})"

    text = re.sub(r'\[([^\]]+)\]\((https?://[^\)]+)\)', replace_md_link, text)

    pattern = re.compile(r'(\*\*.*?\*\*|\*[^\*]+?\*|`[^`]+?`)')
    pos = 0
    for match in pattern.finditer(text):
        if match.start() > pos:
            r = paragraph.add_run(text[pos:match.start()])
            r.bold = bold
            r.italic = italic
            r.font.name = 'Times New Roman'
            r.font.size = Pt(base_font_size)
        token = match.group(0)
        if token.startswith('**') and token.endswith('**'):
            add_inline_tokens(paragraph, token[2:-2], base_font_size=base_font_size, bold=True, italic=italic)
        elif token.startswith('*') and token.endswith('*'):
            add_inline_tokens(paragraph, token[1:-1], base_font_size=base_font_size, bold=bold, italic=True)
        elif token.startswith('`') and token.endswith('`'):
            r = paragraph.add_run(token[1:-1])
            r.bold = bold
            r.italic = True
            r.font.name = 'Times New Roman'
            r.font.size = Pt(base_font_size)
        pos = match.end()

    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        r.bold = bold
        r.italic = italic
        r.font.name = 'Times New Roman'
        r.font.size = Pt(base_font_size)


def compute_col_widths(headers):
    """Anchos optimizados (suman exactamente 15.0 cm = ancho útil en A4 con márgenes de 3 cm)."""
    n = len(headers)
    if n == 4:
        h0 = headers[0].lower()
        if 'ciclo' in h0:
            return [2.8, 4.1, 4.3, 3.8]
        if 'vector' in h0:
            return [2.7, 4.1, 3.9, 4.3]
        return [3.0, 4.0, 4.0, 4.0]
    if n == 5:
        return [2.7, 3.2, 3.3, 3.1, 2.7]
    if n == 3:
        return [4.5, 5.25, 5.25]
    return [15.0 / n] * n


def render_table(table_lines):
    rows_data = [[c.strip() for c in r.strip('|').split('|')] for r in table_lines if not re.match(r'^[\|\s:\-]+$', r)]
    if not rows_data:
        return
    num_cols = len(rows_data[0])
    t = doc.add_table(rows=len(rows_data), cols=num_cols)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_widths = compute_col_widths(rows_data[0])

    for r_idx, row in enumerate(rows_data):
        trPr = t.rows[r_idx]._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        if r_idx == 0:
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

        for c_idx in range(num_cols):
            val = row[c_idx] if c_idx < len(row) else ''
            cell = t.cell(r_idx, c_idx)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            set_cell_margins(cell, top=35, bottom=35, left=65, right=65)
            p = cell.paragraphs[0]
            p.text = ''
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.left_indent = Cm(0)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT

            if r_idx == 0:
                p.paragraph_format.keep_with_next = True
                add_inline_tokens(p, val, base_font_size=9.2, bold=True)
                set_cell_borders(cell, top='single', bottom='single')
                set_cell_shading(cell, 'F3F4F6')
            elif r_idx == len(rows_data) - 1:
                add_inline_tokens(p, val, base_font_size=8.8)
                set_cell_borders(cell, bottom='single')
            else:
                add_inline_tokens(p, val, base_font_size=8.8)
                set_cell_borders(cell)

    set_table_widths(t, col_widths)


in_table = False
table_lines = []
in_code = False
code_lines = []
expect_caption_title = False
just_finished_table = False

for idx_line, line in enumerate(lines):
    raw = line.strip()

    # Cierre diferido de tabla si la línea actual ya no pertenece a la tabla
    if in_table and not (raw.startswith('|') and raw.endswith('|')):
        render_table(table_lines)
        table_lines = []
        in_table = False
        just_finished_table = True

    # Bloques de código (mantener bloque completo unido en una misma página)
    if raw.startswith('```'):
        if in_code:
            for c_i, c_line in enumerate(code_lines):
                p = doc.add_paragraph()
                p.paragraph_format.line_spacing = 1.0
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(1 if c_i < len(code_lines) - 1 else 3)
                p.paragraph_format.left_indent = Cm(0.4)
                if c_i < len(code_lines) - 1:
                    p.paragraph_format.keep_with_next = True
                run = p.add_run(c_line)
                run.font.name = 'Courier New'
                run.font.size = Pt(8.5)
            code_lines = []
            in_code = False
        else:
            in_code = True
            code_lines = []
        continue
    if in_code:
        code_lines.append(line.rstrip('\r\n'))
        continue

    # Citas en bloque (prediagnóstico ilustrativo)
    if raw.startswith('>'):
        q_text = raw.lstrip('> ').strip()
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.left_indent = Cm(0.4)
        if q_text.endswith(':**') or q_text.endswith(':'):
            p.paragraph_format.keep_with_next = True
        add_inline_tokens(p, q_text, base_font_size=10.5)
        continue

    # Acumulación de tabla Markdown
    if raw.startswith('|') and raw.endswith('|'):
        in_table = True
        table_lines.append(raw)
        continue

    if not raw or raw == '---':
        continue

    # Inserción de Figura 1 con Texto Alternativo (ancho 13.0 cm, dentro del rango 12–19 cm de DIFUSIONES)
    if '[Insertar Figura 1 aquí]' in raw:
        if os.path.exists(fig_path):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            run = p.add_run()
            picture = run.add_picture(fig_path, width=Cm(12.4))
            docPr = picture._inline.docPr
            docPr.attrib['title'] = "Figura 1. Arquitectura sociotécnica MCP y supervisión docente activa"
            docPr.attrib['descr'] = (
                "Diagrama de la arquitectura sociotécnica de evaluación continua asistida por agentes, "
                "organizada en tres capas: gobernanza contextual en texto plano, interoperabilidad MCP "
                "de solo lectura y supervisión humana activa (Human-in-the-Loop)."
            )
        continue

    # Título principal del manuscrito (ES en negrita mayúscula centrado; EN en negrita cursiva mayúscula centrado)
    if raw.startswith('# '):
        inner = raw[2:].strip()
        is_italic_title = inner.startswith('*') and inner.endswith('*')
        t_text = inner.strip('*').strip()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(4 if not is_italic_title else 2)
        p.paragraph_format.space_after = Pt(3 if not is_italic_title else 6)
        run = p.add_run(t_text)
        run.bold = True
        run.italic = is_italic_title
        run.font.size = Pt(12)
        run.font.name = 'Times New Roman'
        continue

    # Títulos principales H2 (Negrita, Mayúscula, Centrados — directrices DIFUSIONES)
    if raw.startswith('## '):
        t_text = raw[3:].strip()
        p = doc.add_paragraph(style='Heading 1')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(t_text)
        run.bold = True
        run.font.size = Pt(12)
        run.font.name = 'Times New Roman'
        continue

    # Subtítulos H3 (Negrita, Minúscula / tipo oración, Alineados a la izquierda — directrices DIFUSIONES)
    if raw.startswith('### '):
        t_text = raw[4:].strip()
        p = doc.add_paragraph(style='Heading 2')
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(4.5)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        add_inline_tokens(p, t_text, base_font_size=12, bold=True)
        continue

    # Sub-subtítulos H4 (para anexos/metadatos)
    if raw.startswith('#### '):
        t_text = raw[5:].strip()
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(5)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        add_inline_tokens(p, t_text, base_font_size=11, bold=True)
        continue

    # Etiqueta APA 7 de Tabla o Figura (**Tabla N** / **Figura N**)
    if re.match(r'^\*\*(Tabla|Figura)\s+\d+\*\*$', raw):
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(raw[2:-2])
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        expect_caption_title = True
        continue

    # Título en cursiva inmediatamente posterior a **Tabla N** o **Figura N**
    if expect_caption_title and raw.startswith('*') and raw.endswith('*'):
        expect_caption_title = False
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(raw.strip('*').strip())
        run.italic = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        continue
    expect_caption_title = False

    # Nota APA 7 debajo de Figura o Tabla (*Nota.* ...)
    if raw.startswith('*Nota.*'):
        just_finished_table = False
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(3.5)
        add_inline_tokens(p, raw, base_font_size=10)
        continue

    # Párrafo normal de texto (Times New Roman 12 pt, sencillo, sin sangrías)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(1.5)
    p.paragraph_format.space_before = Pt(5 if just_finished_table else 0)
    just_finished_table = False
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.left_indent = Cm(0)
    add_inline_tokens(p, raw, base_font_size=12)

# Cierre por si el documento terminara con una tabla
if in_table and table_lines:
    render_table(table_lines)

doc.save(out_docx)
print(f"Éxito: Archivo Word generado y actualizado en {out_docx}")
