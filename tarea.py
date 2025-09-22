
import tkinter as tk
from tkinter import ttk, messagebox

class Alumno:
    """
    Clase que representa a un alumno con un id, nombre y descripción.
    """
    def __init__(self, id, nombre, descripcion):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion

    def __str__(self):
        return f"{self.nombre} - {self.descripcion}"

class GestionClase:
    """
    Gestiona la lógica de negocio para la lista de alumnos.
    """
    def __init__(self):
        self.alumnos = []
        self.proximo_id = 1

    def agregar_alumno(self, nombre, descripcion):
        if not nombre or not descripcion:
            messagebox.showwarning("Campo Vacío", "Ambos campos son obligatorios.")
            return None
        alumno = Alumno(self.proximo_id, nombre, descripcion)
        self.alumnos.append(alumno)
        self.proximo_id += 1
        return alumno

    def eliminar_alumno(self, id_alumno):
        id_alumno = int(id_alumno)
        self.alumnos = [a for a in self.alumnos if a.id != id_alumno]

    def modificar_alumno(self, id_alumno, nuevo_nombre, nueva_descripcion):
        if not nuevo_nombre or not nueva_descripcion:
            messagebox.showwarning("Campo Vacío", "Ambos campos son obligatorios.")
            return None
        id_alumno = int(id_alumno)
        for alumno in self.alumnos:
            if alumno.id == id_alumno:
                alumno.nombre = nuevo_nombre
                alumno.descripcion = nueva_descripcion
                return alumno
        return None

class App(tk.Tk):
    """
    Clase principal de la aplicación que construye la interfaz gráfica.
    """
    def __init__(self):
        super().__init__()
        self.title("Gestor de Clase")
        self.geometry("500x450")
        self.resizable(False, False)

        self.gestion = GestionClase()

        # --- Widgets ---
        self.frame_inputs = ttk.LabelFrame(self, text="Información del Alumno")
        self.frame_inputs.pack(padx=10, pady=10, fill="x")

        self.label_nombre = ttk.Label(self.frame_inputs, text="Nombre:")
        self.entry_nombre = ttk.Entry(self.frame_inputs, width=40)
        self.label_desc = ttk.Label(self.frame_inputs, text="Descripción:")
        self.entry_desc = ttk.Entry(self.frame_inputs, width=40)

        self.frame_botones = ttk.Frame(self)
        self.frame_botones.pack(padx=10, pady=5, fill="x")

        self.btn_agregar = ttk.Button(self.frame_botones, text="Agregar", command=self.agregar)
        self.btn_modificar = ttk.Button(self.frame_botones, text="Modificar", command=self.modificar)
        self.btn_eliminar = ttk.Button(self.frame_botones, text="Eliminar", command=self.eliminar)

        self.frame_lista = ttk.LabelFrame(self, text="Lista de Alumnos")
        self.frame_lista.pack(padx=10, pady=10, fill="both", expand=True)

        self.tree = ttk.Treeview(self.frame_lista, columns=("id", "nombre", "descripcion"), show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("descripcion", text="Descripción")
        self.tree.column("id", width=30)

        self.tree.bind("<<TreeviewSelect>>", self.seleccionar_item)

        # --- Layout ---
        self.label_nombre.grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)
        self.label_desc.grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.entry_desc.grid(row=1, column=1, padx=5, pady=5)

        self.btn_agregar.pack(side="left", padx=5)
        self.btn_modificar.pack(side="left", padx=5)
        self.btn_eliminar.pack(side="right", padx=5)

        self.tree.pack(fill="both", expand=True, padx=5, pady=5)

    def limpiar_entradas(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_desc.delete(0, tk.END)
        self.entry_nombre.focus()

    def actualizar_lista(self):
        # Limpiar lista actual
        for i in self.tree.get_children():
            self.tree.delete(i)
        # Poblar con nuevos datos
        for alumno in self.gestion.alumnos:
            self.tree.insert("", tk.END, values=(alumno.id, alumno.nombre, alumno.descripcion))

    def agregar(self):
        nombre = self.entry_nombre.get()
        desc = self.entry_desc.get()
        if self.gestion.agregar_alumno(nombre, desc):
            self.actualizar_lista()
            self.limpiar_entradas()
            messagebox.showinfo("Éxito", "Alumno agregado correctamente.")

    def eliminar(self):
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Sin Selección", "Por favor, selecciona un alumno de la lista.")
            return
        
        item = self.tree.item(seleccion)
        id_alumno = item['values'][0]

        if messagebox.askyesno("Confirmar", f"¿Estás seguro de que quieres eliminar al alumno con ID {id_alumno}?"):
            self.gestion.eliminar_alumno(id_alumno)
            self.actualizar_lista()
            self.limpiar_entradas()
            messagebox.showinfo("Éxito", "Alumno eliminado.")

    def modificar(self):
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Sin Selección", "Por favor, selecciona un alumno para modificar.")
            return

        item_seleccionado = self.tree.item(seleccion)
        id_alumno = item_seleccionado['values'][0]
        
        nuevo_nombre = self.entry_nombre.get()
        nueva_desc = self.entry_desc.get()

        if self.gestion.modificar_alumno(id_alumno, nuevo_nombre, nueva_desc):
            self.actualizar_lista()
            self.limpiar_entradas()
            messagebox.showinfo("Éxito", "Alumno modificado correctamente.")

    def seleccionar_item(self, event):
        seleccion = self.tree.selection()
        if not seleccion:
            return
        
        item = self.tree.item(seleccion)
        _, nombre, desc = item['values']

        self.limpiar_entradas()
        self.entry_nombre.insert(0, nombre)
        self.entry_desc.insert(0, desc)


if __name__ == "__main__":
    app = App()
    app.mainloop()
