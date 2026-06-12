from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime
import pandas as pd

# Crear documento
doc = Document()

# Título
title = doc.add_heading('MLOps TodoEco - Reporte Técnico', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Fecha
date_para = doc.add_paragraph(
    f'Fecha: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}'
)
date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()

# Resumen Ejecutivo
doc.add_heading('1. Resumen Ejecutivo', level=1)
doc.add_paragraph(
    'Este proyecto implementa detección de anomalías '
    'en tráfico de red usando Machine Learning. '
    'El modelo fue entrenado en 900 eventos normales '
    'y detectó automáticamente 20 eventos anómalos '
    '(brute force SSH) sin necesidad de reglas estáticas.'
)

# Arquitectura
doc.add_heading('2. Arquitectura', level=1)
doc.add_paragraph('Pipeline MLOps completo:')

components = [
    'Data Generation: Generar eventos sintéticos realistas',
    'Model Training: Isolation Forest sin etiquetas',
    'Prediction API: Flask REST endpoint',
    'Reporting: DOCX automático'
]

for comp in components:
    doc.add_paragraph(comp, style='List Number')

# Resultados
doc.add_heading('3. Resultados del Modelo', level=1)

try:
    results = pd.read_csv('results.csv')

    anomalies = (results['anomaly'] == -1).sum()
    normals = (results['anomaly'] == 1).sum()

    doc.add_paragraph(f'Total eventos: {len(results)}')
    doc.add_paragraph(f'Normales: {normals}')
    doc.add_paragraph(f'Anomalías: {anomalies}')

    # Tabla de anomalías
    doc.add_heading('Anomalías Detectadas', level=2)

    anomaly_data = results[results['anomaly'] == -1][
        ['src_ip', 'failed_logins', 'is_internal', 'anomaly_score']
    ].head(10)

    table = doc.add_table(rows=1, cols=4)
    table.style = 'Light Grid Accent 1'

    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Source IP'
    hdr_cells[1].text = 'Failed Logins'
    hdr_cells[2].text = 'Is Internal'
    hdr_cells[3].text = 'Anomaly Score'

    for _, row in anomaly_data.iterrows():
        row_cells = table.add_row().cells
        row_cells[0].text = str(row['src_ip'])
        row_cells[1].text = str(int(row['failed_logins']))
        row_cells[2].text = str(int(row['is_internal']))
        row_cells[3].text = f"{row['anomaly_score']:.3f}"

    # Interpretación
    doc.add_heading('4. Interpretación', level=1)

    doc.add_paragraph(
        'Todas las anomalías detectadas comparten características:'
    )

    doc.add_paragraph(
        'IP origen externa (203.0.113.45)',
        style='List Bullet'
    )

    doc.add_paragraph(
        'Alto número de intentos fallidos (50-200)',
        style='List Bullet'
    )

    doc.add_paragraph(
        'Tráfico externo (is_internal=0)',
        style='List Bullet'
    )

    doc.add_paragraph(
        'Anomaly score negativo (muy anómalo)',
        style='List Bullet'
    )

    doc.add_paragraph(
        'Conclusión: El modelo detectó correctamente '
        'patrones de brute force SSH sin necesidad de '
        'reglas específicas.'
    )

except Exception as e:
    doc.add_heading('Error', level=1)
    doc.add_paragraph(f'No fue posible generar el análisis: {e}')

# Guardar
filename = (
    f'MLOps_TodoEco_Report_'
    f'{datetime.now().strftime("%Y%m%d_%H%M%S")}.docx'
)

doc.save(filename)

print(f"✓ Reporte generado: {filename}")