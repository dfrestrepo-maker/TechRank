import tkinter as tk
from tkinter import ttk, messagebox
from ui.colores import *
from data.empleos import EMPLEOS
from data.tecnicos import agregar_tecnico


class PanelAdmin(tk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=NEGRO, **kwargs)
        self._construir()

    def _label(self, parent, texto):
        tk.Label(
            parent, text=texto,
            bg=GRIS_OSCURO, fg=NARANJA_SUAVE,
            font=FUENTE_PEQUEÑA, anchor="w"
        ).pack(fill="x", pady=(10, 2))

    def _construir(self):
        encabezado = tk.Frame(self, bg=GRIS_OSCURO, pady=14)
        encabezado.pack(fill="x")

        tk.Label(
            encabezado,
            text="🛠  ADMINISTRADOR — Registrar Técnico",
            bg=GRIS_OSCURO, fg=NARANJA_FUEGO,
            font=FUENTE_TITULO
        ).pack(side="left", padx=24)

        tk.Frame(self, bg=NARANJA_FUEGO, height=2).pack(fill="x")

        canvas = tk.Canvas(self, bg=NEGRO, bd=0, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        form = tk.Frame(canvas, bg=GRIS_OSCURO, padx=40, pady=30)
        win = canvas.create_window((0, 0), window=form, anchor="nw")

        form.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win, width=e.width))
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

        self._var_nombre     = tk.StringVar()
        self._var_empleo     = tk.StringVar()
        self._var_genero     = tk.StringVar(value="M")
        self._var_disponible = tk.BooleanVar(value=True)
        self._var_precio     = tk.StringVar()
        self._var_puntuacion = tk.DoubleVar(value=3.0)
        self._var_descripcion = tk.StringVar()

        nombres_empleo = [e["nombre"] for e in EMPLEOS]
        self._var_empleo.set(nombres_empleo[0])

        col_izq = tk.Frame(form, bg=GRIS_OSCURO)
        col_izq.pack(side="left", fill="both", expand=True, padx=(0, 20))

        col_der = tk.Frame(form, bg=GRIS_OSCURO)
        col_der.pack(side="left", fill="both", expand=True)

        self._label(col_izq, "NOMBRE COMPLETO")
        tk.Entry(
            col_izq, textvariable=self._var_nombre,
            bg=GRIS_MEDIO, fg=BLANCO, insertbackground=BLANCO,
            font=FUENTE_NORMAL, relief="flat"
        ).pack(fill="x", ipady=5)

        self._label(col_izq, "EMPLEO")
        ttk.Combobox(
            col_izq, textvariable=self._var_empleo,
            values=nombres_empleo, state="readonly",
            font=FUENTE_NORMAL
        ).pack(fill="x")

        self._label(col_izq, "GÉNERO")
        fila_gen = tk.Frame(col_izq, bg=GRIS_OSCURO)
        fila_gen.pack(fill="x")
        for texto, valor in [("♂ Masculino", "M"), ("♀ Femenino", "F")]:
            tk.Radiobutton(
                fila_gen, text=texto,
                variable=self._var_genero, value=valor,
                bg=GRIS_OSCURO, fg=BLANCO_APAGADO,
                selectcolor=GRIS_MEDIO, activebackground=GRIS_OSCURO,
                font=FUENTE_PEQUEÑA
            ).pack(side="left", padx=(0, 12))

        self._label(col_izq, "DISPONIBILIDAD")
        fila_disp = tk.Frame(col_izq, bg=GRIS_OSCURO)
        fila_disp.pack(fill="x")
        for texto, valor in [("✔ Disponible", True), ("✘ Ocupado", False)]:
            tk.Radiobutton(
                fila_disp, text=texto,
                variable=self._var_disponible, value=valor,
                bg=GRIS_OSCURO, fg=BLANCO_APAGADO,
                selectcolor=GRIS_MEDIO, activebackground=GRIS_OSCURO,
                font=FUENTE_PEQUEÑA
            ).pack(side="left", padx=(0, 12))

        self._label(col_der, "PRECIO (COP / servicio)")
        tk.Entry(
            col_der, textvariable=self._var_precio,
            bg=GRIS_MEDIO, fg=BLANCO, insertbackground=BLANCO,
            font=FUENTE_NORMAL, relief="flat"
        ).pack(fill="x", ipady=5)

        self._lbl_pun = tk.Label(
            col_der, text="PUNTUACIÓN: 3.0 ★",
            bg=GRIS_OSCURO, fg=NARANJA_SUAVE,
            font=FUENTE_PEQUEÑA, anchor="w"
        )
        self._lbl_pun.pack(fill="x", pady=(10, 2))

        ttk.Scale(
            col_der, from_=0, to=5, orient="horizontal",
            variable=self._var_puntuacion,
            command=self._actualizar_pun
        ).pack(fill="x")

        self._label(col_der, "DESCRIPCIÓN")
        self._txt_desc = tk.Text(
            col_der, bg=GRIS_MEDIO, fg=BLANCO,
            insertbackground=BLANCO, font=FUENTE_NORMAL,
            relief="flat", height=4, wrap="word"
        )
        self._txt_desc.pack(fill="x", pady=(0, 6))

        tk.Frame(form, bg=GRIS_CLARO, height=1).pack(fill="x", pady=(24, 0))

        botones = tk.Frame(form, bg=GRIS_OSCURO, pady=14)
        botones.pack(fill="x")

        tk.Button(
            botones, text="✚  Registrar Técnico",
            bg=NARANJA_FUEGO, fg=NEGRO,
            font=FUENTE_SUBTIT, relief="flat",
            cursor="hand2", activebackground=NARANJA_SUAVE,
            command=self._registrar, padx=16, pady=8
        ).pack(side="left")

        tk.Button(
            botones, text="↺  Limpiar",
            bg=GRIS_MEDIO, fg=BLANCO_APAGADO,
            font=FUENTE_PEQUEÑA, relief="flat",
            cursor="hand2", activebackground=GRIS_CLARO,
            command=self._limpiar, padx=12, pady=8
        ).pack(side="left", padx=(10, 0))

        self._lbl_estado = tk.Label(
            form, text="",
            bg=GRIS_OSCURO, fg="#2ECC71",
            font=FUENTE_NORMAL
        )
        self._lbl_estado.pack(anchor="w", pady=(8, 0))

    def _actualizar_pun(self, valor):
        self._lbl_pun.configure(text=f"PUNTUACIÓN: {float(valor):.1f} ★")

    def _registrar(self):
        nombre = self._var_nombre.get().strip()
        if not nombre:
            messagebox.showwarning("Campo vacío", "El nombre no puede estar vacío.", parent=self)
            return

        try:
            precio = float(self._var_precio.get().replace(".", "").replace(",", ""))
            if precio <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Precio inválido", "Ingresa un precio válido mayor a 0.", parent=self)
            return

        nombres_empleo = [e["nombre"] for e in EMPLEOS]
        empleo_id = nombres_empleo.index(self._var_empleo.get()) + 1
        descripcion = self._txt_desc.get("1.0", "end").strip()

        nuevo = {
            "nombre":      nombre,
            "genero":      self._var_genero.get(),
            "disponible":  self._var_disponible.get(),
            "precio":      precio,
            "puntuacion":  round(self._var_puntuacion.get(), 1),
            "empleo_id":   empleo_id,
            "descripcion": descripcion if descripcion else "Sin descripción.",
        }

        nuevo_id = agregar_tecnico(nuevo)
        self._lbl_estado.configure(
            text=f"✔  Técnico '{nombre}' registrado con ID #{nuevo_id}",
            fg="#2ECC71"
        )
        self.after(4000, lambda: self._lbl_estado.configure(text=""))

    def _limpiar(self):
        self._var_nombre.set("")
        self._var_empleo.set(EMPLEOS[0]["nombre"])
        self._var_genero.set("M")
        self._var_disponible.set(True)
        self._var_precio.set("")
        self._var_puntuacion.set(3.0)
        self._lbl_pun.configure(text="PUNTUACIÓN: 3.0 ★")
        self._txt_desc.delete("1.0", "end")
        self._lbl_estado.configure(text="")