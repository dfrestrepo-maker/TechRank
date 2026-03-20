import tkinter as tk
from ui.colores import *


def estrellas(puntuacion):
    llenas = int(puntuacion)
    media  = 1 if (puntuacion - llenas) >= 0.5 else 0
    vacias = 5 - llenas - media
    return "★" * llenas + "◐" * media + "☆" * vacias


class TarjetaTecnico(tk.Frame):
    def __init__(self, parent, tecnico, posicion, lista_doble=None, **kwargs):
        super().__init__(parent, bg=GRIS_MEDIO, **kwargs)
        self.configure(bd=0, highlightthickness=1, highlightbackground=GRIS_CLARO)
        self.tecnico     = tecnico
        self.posicion    = posicion
        self.lista_doble = lista_doble
        self._construir(tecnico, posicion)
        self._bind_hover(self)

    def _bind_hover(self, widget):
        widget.bind("<Enter>",    self._hover_on)
        widget.bind("<Leave>",    self._hover_off)
        widget.bind("<Button-1>", self._abrir_detalle)
        for child in widget.winfo_children():
            self._bind_hover(child)

    def _construir(self, t, pos):
        color_pos = NARANJA_FUEGO if pos == 1 else NARANJA_SUAVE if pos == 2 else AMARILLO if pos == 3 else GRIS_CLARO

        encabezado = tk.Frame(self, bg=color_pos, padx=10, pady=6)
        encabezado.pack(fill="x")

        tk.Label(encabezado, text=f"#{pos}  {t['nombre']}",
                 bg=color_pos, fg=NEGRO, font=FUENTE_SUBTIT, anchor="w").pack(side="left")

        badge       = "✔ Disponible" if t["disponible"] else "✘ Ocupado"
        color_badge = "#2ECC71" if t["disponible"] else ROJO_VIVO
        tk.Label(encabezado, text=badge, bg=color_badge, fg=BLANCO,
                 font=FUENTE_PEQUEÑA, padx=6, pady=2).pack(side="right", padx=4)

        cuerpo = tk.Frame(self, bg=GRIS_MEDIO, padx=12, pady=8)
        cuerpo.pack(fill="x")

        tk.Label(cuerpo, text=estrellas(t["puntuacion"]) + f"  {t['puntuacion']:.1f}",
                 bg=GRIS_MEDIO, fg=AMARILLO, font=FUENTE_ESTREL).grid(row=0, column=0, sticky="w")

        genero_txt = "♂ Hombre" if t["genero"] == "M" else "♀ Mujer"
        tk.Label(cuerpo, text=genero_txt, bg=GRIS_MEDIO, fg=BLANCO_APAGADO,
                 font=FUENTE_PEQUEÑA).grid(row=0, column=1, sticky="e", padx=(30, 0))

        tk.Label(cuerpo, text=f"$ {t['precio']:,.0f} COP / servicio",
                 bg=GRIS_MEDIO, fg=NARANJA_SUAVE,
                 font=FUENTE_NORMAL).grid(row=1, column=0, sticky="w", pady=(4, 0))

        tk.Label(cuerpo, text="Ver detalle →", bg=GRIS_MEDIO, fg=GRIS_TEXTO,
                 font=FUENTE_PEQUEÑA).grid(row=1, column=1, sticky="e", padx=(30, 0), pady=(4, 0))

        cuerpo.columnconfigure(1, weight=1)

    def _hover_on(self, _):
        self.configure(highlightbackground=NARANJA_FUEGO)

    def _hover_off(self, _):
        self.configure(highlightbackground=GRIS_CLARO)

    def _abrir_detalle(self, _):
        if self.lista_doble:
            self.lista_doble.ir_a_posicion(self.posicion - 1)
        VentanaDetalle(self, self.tecnico, self.lista_doble)


class VentanaDetalle(tk.Toplevel):
    def __init__(self, parent, tecnico, lista_doble=None):
        super().__init__(parent)
        self.title(f"Detalle — {tecnico['nombre']}")
        self.geometry("460x440")
        self.resizable(False, False)
        self.configure(bg=GRIS_OSCURO)
        self.grab_set()
        self.lista_doble = lista_doble
        self._construir(tecnico)

    def _construir(self, t):
        from data.empleos import EMPLEOS
        nombre_empleo = EMPLEOS[t["empleo_id"] - 1]["nombre"]
        icono_empleo  = EMPLEOS[t["empleo_id"] - 1]["icono"]

        encabezado = tk.Frame(self, bg=NARANJA_FUEGO, padx=20, pady=14)
        encabezado.pack(fill="x")

        tk.Label(encabezado, text=t["nombre"], bg=NARANJA_FUEGO, fg=NEGRO,
                 font=("Segoe UI", 16, "bold")).pack(anchor="w")
        tk.Label(encabezado, text=f"{icono_empleo}  {nombre_empleo}",
                 bg=NARANJA_FUEGO, fg=GRIS_OSCURO, font=FUENTE_NORMAL).pack(anchor="w")

        cuerpo = tk.Frame(self, bg=GRIS_OSCURO, padx=24, pady=14)
        cuerpo.pack(fill="both", expand=True)

        tk.Label(cuerpo, text=estrellas(t["puntuacion"]) + f"  {t['puntuacion']:.1f}",
                 bg=GRIS_OSCURO, fg=AMARILLO,
                 font=("Segoe UI", 16, "bold")).pack(anchor="w")

        tk.Frame(cuerpo, bg=GRIS_CLARO, height=1).pack(fill="x", pady=8)

        filas = [
            ("Género",        "♂ Hombre" if t["genero"] == "M" else "♀ Mujer"),
            ("Disponibilidad","✔ Disponible" if t["disponible"] else "✘ Ocupado"),
            ("Precio",        f"$ {t['precio']:,.0f} COP / servicio"),
        ]
        for etiqueta, valor in filas:
            fila = tk.Frame(cuerpo, bg=GRIS_OSCURO)
            fila.pack(fill="x", pady=2)
            tk.Label(fila, text=etiqueta + ":", bg=GRIS_OSCURO, fg=GRIS_TEXTO,
                     font=FUENTE_PEQUEÑA, width=14, anchor="w").pack(side="left")
            color_val = "#2ECC71" if "Disponible" in valor else ROJO_VIVO if "Ocupado" in valor else NARANJA_SUAVE if "COP" in valor else BLANCO
            tk.Label(fila, text=valor, bg=GRIS_OSCURO, fg=color_val,
                     font=FUENTE_NORMAL, anchor="w").pack(side="left")

        tk.Frame(cuerpo, bg=GRIS_CLARO, height=1).pack(fill="x", pady=8)

        tk.Label(cuerpo, text="Descripción:", bg=GRIS_OSCURO, fg=GRIS_TEXTO,
                 font=FUENTE_PEQUEÑA, anchor="w").pack(fill="x")
        tk.Label(cuerpo, text=t.get("descripcion", "Sin descripción."),
                 bg=GRIS_OSCURO, fg=BLANCO_APAGADO, font=FUENTE_NORMAL,
                 wraplength=380, justify="left", anchor="w").pack(fill="x", pady=(4, 0))

        if self.lista_doble:
            self._lbl_pos = tk.Label(
                cuerpo,
                text=self._texto_posicion(),
                bg=GRIS_OSCURO, fg=GRIS_TEXTO, font=FUENTE_PEQUEÑA
            )
            self._lbl_pos.pack(anchor="center", pady=(10, 0))

        pie = tk.Frame(self, bg=GRIS_OSCURO, pady=10)
        pie.pack(fill="x", padx=20)

        if self.lista_doble:
            self._btn_ant = tk.Button(
                pie, text="← Anterior",
                bg=GRIS_MEDIO, fg=BLANCO_APAGADO,
                font=FUENTE_PEQUEÑA, relief="flat", cursor="hand2",
                activebackground=GRIS_CLARO, padx=12, pady=6,
                command=self._ir_anterior,
                state="normal" if self.lista_doble.tiene_anterior() else "disabled"
            )
            self._btn_ant.pack(side="left")

        tk.Button(pie, text="✕  Cerrar", bg=GRIS_MEDIO, fg=BLANCO_APAGADO,
                  font=FUENTE_PEQUEÑA, relief="flat", cursor="hand2",
                  activebackground=GRIS_CLARO, command=self.destroy,
                  padx=12, pady=6).pack(side="left", padx=(8, 0))

        if self.lista_doble:
            self._btn_sig = tk.Button(
                pie, text="Siguiente →",
                bg=NARANJA_FUEGO, fg=NEGRO,
                font=FUENTE_PEQUEÑA, relief="flat", cursor="hand2",
                activebackground=NARANJA_SUAVE, padx=12, pady=6,
                command=self._ir_siguiente,
                state="normal" if self.lista_doble.tiene_siguiente() else "disabled"
            )
            self._btn_sig.pack(side="right")

    def _texto_posicion(self):
        pos   = self.lista_doble.posicion_actual() + 1
        total = self.lista_doble.tamanio
        return f"Técnico {pos} de {total}"

    def _ir_siguiente(self):
        tecnico = self.lista_doble.siguiente()
        if tecnico:
            self.destroy()
            VentanaDetalle(self.master, tecnico, self.lista_doble)

    def _ir_anterior(self):
        tecnico = self.lista_doble.anterior()
        if tecnico:
            self.destroy()
            VentanaDetalle(self.master, tecnico, self.lista_doble)