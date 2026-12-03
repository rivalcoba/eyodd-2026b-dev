# Importando la clase Stack desde el módulo s02t0502_stacks
from s02t0502_stacks import Stack
import tkinter as tk

class DrawApp:
  def __init__(self, window):
    self.window = window
    self.window.title("Dibujando con stacks")
    # Variables para el seguimiento del dibujo
    self.current_color = "black"
    self.previous_x = None
    self.previous_y = None

    # Creando el canvas donde se dibujará
    self.canvas = tk.Canvas(
      self.window,
      width=700,
      height=450,
      bg="white")
    
    # pack organiza los widgets dentro del contenedor; 
    # por defecto, los acomoda de arriba hacia abajo.
    self.canvas.pack(padx=10, pady=10)

    # Agregando los eventos
    self.canvas.bind("<ButtonPress-1>", self.start_stroke)
    self.canvas.bind("<B1-Motion>", self.draw_stroke)
    self.canvas.bind("<ButtonRelease-1>", self.end_stroke)

  def start_stroke(self, event):
    self.current_stroke = []
    self.previous_x = event.x
    self.previous_y = event.y

    radius = 3
    # Dibujando un punto inicial en el canvas
    dot = self.canvas.create_oval(
      event.x - radius, event.y - radius, # x0,y0
      event.x + radius, event.y + radius, # x1,y1
      fill=self.current_color,
      outline=self.current_color
    )
    # Agregando el punto inicial al trazo actual
    self.current_stroke.append(dot)

  def draw_stroke(self, event):
    # si no hay coordenadas anteriores no se puede dibujar una línea
    if self.previous_x is None or self.previous_y is None:
      return

    # Dibujando la línea desde las coordenadas anteriores hasta las actuales
    segment = self.canvas.create_line(
      self.previous_x, self.previous_y,
      event.x, event.y,
      fill=self.current_color,
      width=6,
      capstyle=tk.ROUND, # Estilo de los extremos de la línea
    )
    # Agregando la línea al trazo actual
    self.current_stroke.append(segment)

    # Actualizando las coordenadas anteriores
    self.previous_x = event.x
    self.previous_y = event.y

  # Final de dibujado
  def end_stroke(self,event):
    # Reiniciando las coordenadas anteriores
    self.previous_x = None
    self.previous_y = None
    # Aquí se podría agregar el trazo actual a un stack de trazos si se desea
    self.current_stroke = []

if __name__ == "__main__":
  # Creando el contexto grafico de dibujo
  window = tk.Tk()
  # Pasando el contexto gragico a la app
  app = DrawApp(window)
  # Lanzamos el loop principal de la aplicación
  app.window.mainloop()