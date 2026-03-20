import tkinter as tk
from tkinter import ttk
from ui.colores import *
from ui.panel_filtros import PanelFiltros
from ui.panel_admin import PanelAdmin
from ui.tarjeta_tecnico import TarjetaTecnico
from logic.rankeador import obtener_ranking
from data.empleos import EMPLEOS
from structures.pila_historial import PilaHistorial
from structures.lista_doble import ListaDoble


class VentanaPrincipal:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("TechRank — Sistema de Rankeo de Técnicos")
        self.root.geometry("1140x720")
        self.root.minsize(960, 620)
        self.root.configure(bg=NEGRO)

        self.historial     = PilaHistorial(capacidad=10)
        self.lista_doble   = ListaDoble()

        self._estilo_ttk()
        self._construir()

    def _estilo_ttk(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("TCombobox",
            fieldbackground=GRIS_MEDIO, background=GRIS_MEDIO,
            foreground=BLANCO, arrowcolor=NARANJA_FUEGO,
            bordercolor=GRIS_CLARO, lightcolor=GRIS_MEDIO, darkcolor=GRIS_MEDIO)
        estilo.configure("TScale",
            troughcolor=GRIS_CLARO, background=NARANJA_FUEGO)
        estilo.configure("TNotebook", background=NEGRO, borderwidth=0)
        estilo.configure("TNotebook.Tab",
            background=GRIS_MEDIO, foreground=BLANCO_APAGADO,
            padding=(18, 8), font=("Segoe UI", 11, "bold"), borderwidth=0)
        estilo.map("TNotebook.Tab",
            background=[("selected", NARANJA_FUEGO)],
            foreground=[("selected", NEGRO)])
        estilo.configure("Vertical.TScrollbar",
            background=GRIS_MEDIO, troughcolor=GRIS_OSCURO, arrowcolor=NARANJA_FUEGO)

    def _construir(self):
        encabezado = tk.Frame(self.root, bg=GRIS_OSCURO, pady=10)
        encabezado.pack(fill="x")

        tk.Label(encabezado, text="⚡ TECHRANK",
                 bg=GRIS_OSCURO, fg=NARANJA_FUEGO,
                 font=("Segoe UI", 22, "bold")).pack(side="left", padx=24)
        tk.Label(encabezado, text="Encuentra al mejor técnico para tu necesidad",
                 bg=GRIS_OSCURO, fg=GRIS_TEXTO,
                 font=FUENTE_NORMAL).pack(side="left", padx=4)

        tk.Frame(self.root, bg=NARANJA_FUEGO, height=2).pack(fill="x")

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True)

        self._tab_busqueda = tk.Frame(notebook, bg=NEGRO)
        self._tab_admin    = tk.Frame(notebook, bg=NEGRO)

        notebook.add(self._tab_busqueda, text="🔍  Búsqueda")
        notebook.add(self._tab_admin,    text="🛠  Administrador")

        self._construir_busqueda()
        PanelAdmin(self._tab_admin).pack(fill="both", expand=True)

    def _construir_busqueda(self):
        cuerpo = tk.Frame(self._tab_busqueda, bg=NEGRO)
        cuerpo.pack(fill="both", expand=True)

        self.panel_filtros = PanelFiltros(cuerpo, callback_buscar=self._buscar)
        self.panel_filtros.pack(side="left", fill="y")

        tk.Frame(cuerpo, bg=GRIS_CLARO, width=1).pack(side="left", fill="y")

        area_derecha = tk.Frame(cuerpo, bg=NEGRO)
        area_derecha.pack(side="left", fill="both", expand=True)

        barra = tk.Frame(area_derecha, bg=NEGRO, padx=16, pady=6)
        barra.pack(fill="x")

        self._lbl_info = tk.Label(barra, text="Selecciona un empleo y presiona BUSCAR",
                                   bg=NEGRO, fg=GRIS_TEXTO, font=FUENTE_PEQUEÑA, anchor="w")
        self._lbl_info.pack(side="left", fill="x", expand=True)

        self._btn_historial = tk.Button(
            barra, text="↩ Última búsqueda",
            bg=GRIS_MEDIO, fg=BLANCO_APAGADO,
            font=FUENTE_PEQUEÑA, relief="flat", cursor="hand2",
            activebackground=GRIS_CLARO, padx=10, pady=4,
            command=self._deshacer_busqueda,
            state="disabled"
        )
        self._btn_historial.pack(side="right", padx=(8, 0))

        self._btn_ver_historial = tk.Button(
            barra, text="📋 Historial",
            bg=GRIS_MEDIO, fg=BLANCO_APAGADO,
            font=FUENTE_PEQUEÑA, relief="flat", cursor="hand2",
            activebackground=GRIS_CLARO, padx=10, pady=4,
            command=self._mostrar_historial,
            state="disabled"
        )
        self._btn_ver_historial.pack(side="right")

        canvas_frame = tk.Frame(area_derecha, bg=NEGRO)
        canvas_frame.pack(fill="both", expand=True)

        self._canvas = tk.Canvas(canvas_frame, bg=NEGRO, bd=0, highlightthickness=0)
        scrollbar    = ttk.Scrollbar(canvas_frame, orient="vertical", command=self._canvas.yview)
        self._canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self._canvas.pack(side="left", fill="both", expand=True)

        self._frame_resultados = tk.Frame(self._canvas, bg=NEGRO)
        self._canvas_window    = self._canvas.create_window(
            (0, 0), window=self._frame_resultados, anchor="nw")

        self._frame_resultados.bind("<Configure>", self._ajustar_scroll)
        self._canvas.bind("<Configure>", self._ajustar_ancho)
        self._canvas.bind_all("<MouseWheel>", self._scroll_mouse)

        self._buscar(empleo_id=1)

    def _ajustar_scroll(self, _=None):
        self._canvas.configure(scrollregion=self._canvas.bbox("all"))

    def _ajustar_ancho(self, evento):
        self._canvas.itemconfig(self._canvas_window, width=evento.width)

    def _scroll_mouse(self, evento):
        self._canvas.yview_scroll(int(-1 * (evento.delta / 120)), "units")

    def _buscar(self, empleo_id, genero=None, disponible=None,
                precio_max=None, puntuacion_min=None, desde_historial=False):

        if not desde_historial:
            busqueda = {
                "empleo_id":     empleo_id,
                "genero":        genero,
                "disponible":    disponible,
                "precio_max":    precio_max,
                "puntuacion_min":puntuacion_min,
                "etiqueta":      self._etiqueta_busqueda(empleo_id, genero, disponible, precio_max, puntuacion_min)
            }
            self.historial.apilar(busqueda)
            self._actualizar_botones_historial()

        for widget in self._frame_resultados.winfo_children():
            widget.destroy()

        resultados = obtener_ranking(
            empleo_id=empleo_id, genero=genero,
            disponible=disponible, precio_max=precio_max,
            puntuacion_min=puntuacion_min
        )

        self.lista_doble.cargar_desde_lista(resultados)

        nombre_empleo = EMPLEOS[empleo_id - 1]["nombre"]
        icono         = EMPLEOS[empleo_id - 1]["icono"]

        if not resultados:
            tk.Label(self._frame_resultados,
                     text="😕  No se encontraron técnicos con estos filtros.",
                     bg=NEGRO, fg=GRIS_TEXTO, font=FUENTE_SUBTIT, pady=40).pack()
            self._lbl_info.configure(text=f"{icono} {nombre_empleo}  —  0 resultados")
            return

        self._lbl_info.configure(
            text=f"{icono} {nombre_empleo}  —  {len(resultados)} técnico(s) encontrado(s)"
        )

        for i, tecnico in enumerate(resultados, start=1):
            TarjetaTecnico(
                self._frame_resultados,
                tecnico=tecnico,
                posicion=i,
                lista_doble=self.lista_doble
            ).pack(fill="x", padx=16, pady=6)

    def _etiqueta_busqueda(self, empleo_id, genero, disponible, precio_max, puntuacion_min):
        partes = [EMPLEOS[empleo_id - 1]["nombre"]]
        if genero == "M":
            partes.append("Hombre")
        elif genero == "F":
            partes.append("Mujer")
        if disponible is True:
            partes.append("Disponible")
        elif disponible is False:
            partes.append("Ocupado")
        if precio_max:
            partes.append(f"≤ ${precio_max:,.0f}")
        if puntuacion_min:
            partes.append(f"≥ {puntuacion_min:.1f}★")
        return "  ·  ".join(partes)

    def _deshacer_busqueda(self):
        self.historial.desapilar()
        anterior = self.historial.ver_cima()
        if anterior:
            self._buscar(
                empleo_id=anterior["empleo_id"],
                genero=anterior["genero"],
                disponible=anterior["disponible"],
                precio_max=anterior["precio_max"],
                puntuacion_min=anterior["puntuacion_min"],
                desde_historial=True
            )
        self._actualizar_botones_historial()

    def _actualizar_botones_historial(self):
        tiene = self.historial.tamanio > 1
        self._btn_historial.configure(state="normal" if tiene else "disabled")
        self._btn_ver_historial.configure(
            state="normal" if not self.historial.esta_vacia() else "disabled")

    def _mostrar_historial(self):
        ventana = tk.Toplevel(self.root)
        ventana.title("Historial de búsquedas")
        ventana.geometry("460x360")
        ventana.configure(bg=GRIS_OSCURO)
        ventana.grab_set()

        tk.Label(ventana, text="📋  Historial de búsquedas",
                 bg=GRIS_OSCURO, fg=NARANJA_FUEGO,
                 font=FUENTE_SUBTIT, pady=12).pack()
        tk.Frame(ventana, bg=NARANJA_FUEGO, height=2).pack(fill="x")

        contenedor = tk.Frame(ventana, bg=GRIS_OSCURO, padx=20, pady=12)
        contenedor.pack(fill="both", expand=True)

        lista = self.historial.obtener_lista()
        if not lista:
            tk.Label(contenedor, text="No hay búsquedas registradas.",
                     bg=GRIS_OSCURO, fg=GRIS_TEXTO, font=FUENTE_NORMAL).pack(pady=20)
        else:
            for i, b in enumerate(lista, start=1):
                fila = tk.Frame(contenedor, bg=GRIS_MEDIO, pady=6, padx=12)
                fila.pack(fill="x", pady=3)
                prefijo = "▶  " if i == 1 else f"{i}.  "
                color   = NARANJA_FUEGO if i == 1 else BLANCO_APAGADO
                tk.Label(fila, text=prefijo + b["etiqueta"],
                         bg=GRIS_MEDIO, fg=color,
                         font=FUENTE_PEQUEÑA, anchor="w").pack(fill="x")

        tk.Button(ventana, text="Cerrar", bg=GRIS_MEDIO, fg=BLANCO_APAGADO,
                  font=FUENTE_PEQUEÑA, relief="flat", cursor="hand2",
                  activebackground=GRIS_CLARO, command=ventana.destroy,
                  padx=14, pady=6).pack(pady=10)

    def iniciar(self):
        self.root.mainloop()