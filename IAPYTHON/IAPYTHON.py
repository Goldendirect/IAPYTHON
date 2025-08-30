import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox

class ConversorAnimado(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Configuración de la Ventana ---
        self.title("Conversor de Temperatura Profesional")
        self.geometry("700x500")
        self.resizable(False, False)
        self.configure(fg_color="#F0F8FF") # Fondo blanco azulado

        # --- Paleta de Colores Vibrantes ---
        self.COLORS = {
            "celsius": "#FF6347",     # Rojo vivo
            "fahrenheit": "#4682B4",  # Azul acero
            "kelvin": "#9ACD32",      # Verde amarillento
            "text_dark": "#1C1C1C",   # Gris oscuro
            "text_light": "#FFFFFF"   # Blanco
        }

        self.crear_widgets()

    def crear_widgets(self):
        # Frame lateral para las opciones
        self.sidebar_frame = ctk.CTkFrame(self, fg_color="#F8F8FF", corner_radius=10, height=500, width=250)
        self.sidebar_frame.pack(side="left", fill="y", padx=20, pady=20)
        self.sidebar_frame.pack_propagate(False)

        # Frame principal para el contenido
        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)
        
        # Título principal
        self.title_label = ctk.CTkLabel(self.sidebar_frame, text="Conversor", font=("Arial", 30, "bold"), text_color=self.COLORS["text_dark"])
        self.title_label.pack(pady=20, padx=10)

        # Botones para seleccionar la unidad base
        self.buttons = {}
        for text, color, unit in [("Celsius", self.COLORS["celsius"], "celsius"), 
                                  ("Fahrenheit", self.COLORS["fahrenheit"], "fahrenheit"), 
                                  ("Kelvin", self.COLORS["kelvin"], "kelvin")]:
            btn = ctk.CTkButton(self.sidebar_frame, text=f"Desde {text}", fg_color=color, hover_color=color, text_color=self.COLORS["text_light"], font=("Arial", 14, "bold"), height=40, corner_radius=10, command=lambda u=unit: self.mostrar_seccion(u))
            btn.pack(fill="x", pady=10, padx=20)
            self.buttons[unit] = btn

        self.mostrar_seccion("celsius")

    def mostrar_seccion(self, unidad_base):
        # Limpiar el frame principal antes de mostrar una nueva sección
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        # Variables para los campos de entrada
        self.vars = {
            "celsius": tk.StringVar(),
            "fahrenheit": tk.StringVar(),
            "kelvin": tk.StringVar()
        }

        # Título de la sección
        color_base = self.COLORS[unidad_base]
        ctk.CTkLabel(self.main_frame, text=f"Desde {unidad_base.capitalize()}", font=("Arial", 24, "bold"), text_color=color_base).pack(pady=20)
        
        # Campo de entrada y etiquetas para la conversión
        units = ["celsius", "fahrenheit", "kelvin"]
        units.remove(unidad_base)
        units.insert(0, unidad_base) # Pone la unidad base al principio

        for i, unit in enumerate(units):
            # Contenedor para cada entrada
            entry_container = ctk.CTkFrame(self.main_frame, fg_color="transparent")
            entry_container.pack(fill="x", pady=10)

            # Etiqueta
            ctk.CTkLabel(entry_container, text=unit.capitalize(), font=("Arial", 16, "bold"), width=120, text_color=self.COLORS["text_dark"]).pack(side="left", padx=(0, 10))

            # Campo de entrada
            entry = ctk.CTkEntry(entry_container, textvariable=self.vars[unit], font=("Arial", 16), width=200, height=40, corner_radius=10)
            entry.pack(side="left", expand=True, fill="x")
            
            if unit == unidad_base:
                entry.configure(placeholder_text="Ingresa el valor", fg_color=self.COLORS["text_light"], text_color=self.COLORS["text_dark"])
                # Aquí está el cambio clave: pasamos la variable directamente
                entry.bind("<KeyRelease>", lambda event, var=self.vars[unit]: self.convertir_temperatura(var))
                self.main_entry = entry
            else:
                entry.configure(state="readonly", fg_color="#E0E0E0")

    # La función de conversión ahora acepta la variable de control como argumento
    def convertir_temperatura(self, variable_actual):
        try:
            valor = variable_actual.get()
            
            if not valor:
                self.vars["celsius"].set("")
                self.vars["fahrenheit"].set("")
                self.vars["kelvin"].set("")
                return

            valor = float(valor)
            
            # Lógica de conversión basada en la variable actual
            if variable_actual == self.vars["celsius"]:
                self.vars["fahrenheit"].set(f"{(valor * 9/5) + 32:.2f}")
                self.vars["kelvin"].set(f"{valor + 273.15:.2f}")
            elif variable_actual == self.vars["fahrenheit"]:
                celsius = (valor - 32) * 5/9
                self.vars["celsius"].set(f"{celsius:.2f}")
                self.vars["kelvin"].set(f"{celsius + 273.15:.2f}")
            elif variable_actual == self.vars["kelvin"]:
                celsius = valor - 273.15
                self.vars["celsius"].set(f"{celsius:.2f}")
                self.vars["fahrenheit"].set(f"{(celsius * 9/5) + 32:.2f}")

        except (ValueError, IndexError):
            # Retroalimentación visual en lugar de un pop-up
            self.main_entry.configure(fg_color="#FFB3B3") # Fondo rojo suave para indicar error
            self.after(2000, lambda: self.main_entry.configure(fg_color=self.COLORS["text_light"]))

if __name__ == "__main__":
    app = ConversorAnimado()
    app.mainloop()
