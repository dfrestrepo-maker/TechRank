import tkinter as tk
from tkinter import ttk
from ui.colores import *
from data.empleos import EMPLEOS


class PanelFiltros(tk.Frame):
    def __init__(self, parent, callback_buscar, **kwargs):
        super().__init__(parent, bg=GRIS_OSCURO, width=260, **kwargs)
        self.pack_propagate(False)
        self.callback_buscar = callback_buscar

        self._var_empleo      = tk.StringVar()
        self._var_genero      = tk.StringVar(value="Todos")
        self._var_disponible  = tk.StringVar(value="Todos")
        self._var_precio_max  = tk.StringVar(value="")
        self._var_puntuacion  = tk.DoubleVar(value=0.0)

        self._construir()

    def _label(self, parent, texto):
        tk.Label(
            parent,
            text=texto,
            bg=GRIS_OSCURO,
            fg=NARANJA_SUAVE,
            font=FUENTE_PEQUEÑA,
            anchor="w"
        ).pack(fill="x", pady=(10, 2))

    def _construir(self):
        tk.Label(
            self,
            text="⚙  FILTROS",
            bg=GRIS_OSCURO,
            fg=NARANJA_FUEGO,
            font=FUENTE_TITULO
        ).pack(pady=(18, 6))

        tk.Frame(self, bg=NARANJA_FUEGO, height=2).pack(fill="x", padx=16, pady=(0, 10))

        contenedor = tk.Frame(self, bg=GRIS_OSCURO, padx=16)
        contenedor.pack(fill="x")

        self._label(contenedor, "EMPLEO")
        nombres = [e["nombre"] for e in EMPLEOS]
        self._var_empleo.set(nombres[0])
        combo_empleo = ttk.Combobox(
            contenedor,
            textvariable=self._var_empleo,
            values=nombres,
            state="readonly",
            font=FUENTE_NORMAL
        )
        combo_empleo.pack(fill="x")

        self._label(contenedor, "GÉNERO")
        for opcion in ["Todos", "Masculino", "Femenino"]:
            tk.Radiobutton(
                contenedor,
                text=opcion,
                variable=self._var_genero,
                value=opcion,
                bg=GRIS_OSCURO,
                fg=BLANCO_APAGADO,
                selectcolor=GRIS_MEDIO,
                activebackground=GRIS_OSCURO,
                font=FUENTE_PEQUEÑA
            ).pack(anchor="w")

        self._label(contenedor, "DISPONIBILIDAD")
        for opcion in ["Todos", "Disponible", "Ocupado"]:
            tk.Radiobutton(
                contenedor,
                text=opcion,
                variable=self._var_disponible,
                value=opcion,
                bg=GRIS_OSCURO,
                fg=BLANCO_APAGADO,
                selectcolor=GRIS_MEDIO,
                activebackground=GRIS_OSCURO,
                font=FUENTE_PEQUEÑA
            ).pack(anchor="w")

        self._label(contenedor, "PRECIO MÁXIMO (COP)")
        tk.Entry(
            contenedor,
            textvariable=self._var_precio_max,
            bg=GRIS_MEDIO,
            fg=BLANCO,
            insertbackground=BLANCO,
            font=FUENTE_NORMAL,
            relief="flat"
        ).pack(fill="x", ipady=4)

        self._label(contenedor, f"PUNTUACIÓN MÍNIMA: {self._var_puntuacion.get():.1f} ★")
        self._lbl_puntuacion = tk.Label(
            contenedor,
            text=f"{self._var_puntuacion.get():.1f} ★",
            bg=GRIS_OSCURO,
            fg=AMARILLO,
            font=FUENTE_PEQUEÑA
        )
        self._lbl_puntuacion.pack(anchor="e")

        ttk.Scale(
            contenedor,
            from_=0,
            to=5,
            orient="horizontal",
            variable=self._var_puntuacion,
            command=self._actualizar_label_puntuacion
        ).pack(fill="x")

        tk.Frame(self, bg=GRIS_CLARO, height=1).pack(fill="x", padx=16, pady=16)

        tk.Button(
            self,
            text="🔍  BUSCAR",
            bg=NARANJA_FUEGO,
            fg=NEGRO,
            font=FUENTE_SUBTIT,
            relief="flat",
            cursor="hand2",
            activebackground=NARANJA_SUAVE,
            command=self._ejecutar_busqueda,
            padx=10, pady=8
        ).pack(fill="x", padx=16)

        tk.Button(
            self,
            text="↺  Limpiar filtros",
            bg=GRIS_MEDIO,
            fg=BLANCO_APAGADO,
            font=FUENTE_PEQUEÑA,
            relief="flat",
            cursor="hand2",
            activebackground=GRIS_CLARO,
            command=self._limpiar,
            padx=10, pady=6
        ).pack(fill="x", padx=16, pady=(6, 0))

    def _actualizar_label_puntuacion(self, valor):
        self._lbl_puntuacion.configure(text=f"{float(valor):.1f} ★")

    def _ejecutar_busqueda(self):
        nombres = [e["nombre"] for e in EMPLEOS]
        empleo_id = nombres.index(self._var_empleo.get()) + 1

        genero = None
        if self._var_genero.get() == "Masculino":
            genero = "M"
        elif self._var_genero.get() == "Femenino":
            genero = "F"

        disponible = None
        if self._var_disponible.get() == "Disponible":
            disponible = True
        elif self._var_disponible.get() == "Ocupado":
            disponible = False

        precio_max = None
        try:
            precio_max = float(self._var_precio_max.get().replace(".", "").replace(",", ""))
        except ValueError:
            precio_max = None

        puntuacion_min = self._var_puntuacion.get()
        if puntuacion_min == 0.0:
            puntuacion_min = None

        self.callback_buscar(
            empleo_id=empleo_id,
            genero=genero,
            disponible=disponible,
            precio_max=precio_max,
            puntuacion_min=puntuacion_min
        )

    def _limpiar(self):
        nombres = [e["nombre"] for e in EMPLEOS]
        self._var_empleo.set(nombres[0])
        self._var_genero.set("Todos")
        self._var_disponible.set("Todos")
        self._var_precio_max.set("")
        self._var_puntuacion.set(0.0)
        self._lbl_puntuacion.configure(text="0.0 ★")