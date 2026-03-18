import tkinter as tk
from tkinter import filedialog

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Conversor de Excel a Actas PDF")
ventana.geometry("600x400")

# Sección: Cargar Excel
frame_excel = tk.LabelFrame(ventana, text="Seleccionar Archivo Excel", padx=10, pady=10)
frame_excel.pack(fill="x", padx=10, pady=5)

btn_cargar = tk.Button(frame_excel, text="Cargar Excel", width=20)
btn_cargar.pack()

# Sección: Opciones de normalización
frame_opciones = tk.LabelFrame(ventana, text="Opciones de Normalización", padx=10, pady=10)
frame_opciones.pack(fill="x", padx=10, pady=5)

var_limpiar = tk.BooleanVar()
var_estandarizar = tk.BooleanVar()

chk_limpiar = tk.Checkbutton(frame_opciones, text="Limpiar Datos", variable=var_limpiar)
chk_estandarizar = tk.Checkbutton(frame_opciones, text="Estandarizar Formato", variable=var_estandarizar)

chk_limpiar.pack(anchor="w")
chk_estandarizar.pack(anchor="w")

# Sección: Vista previa del acta
frame_vista = tk.LabelFrame(ventana, text="Vista Previa del Acta", padx=10, pady=10)
frame_vista.pack(fill="both", expand=True, padx=10, pady=5)

preview_text = """ACTA DE REUNIÓN
Fecha: [DD/MM/AAAA]
Participantes: [Listado de nombres]

Orden del Día:
• Punto 1
• Punto 2
• Punto 3
"""
txt_preview = tk.Text(frame_vista, height=10)
txt_preview.insert("1.0", preview_text)
txt_preview.pack(fill="both", expand=True)

# Botón final
btn_convertir = tk.Button(ventana, text="Convertir a PDF", bg="blue", fg="white", height=2)
btn_convertir.pack(fill="x", padx=10, pady=10)

# Ejecutar ventana
ventana.mainloop()
