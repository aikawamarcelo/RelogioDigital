

import tkinter as tk 
import time
from PIL import Image, ImageTk
# 1. Cria a janela principal

root = tk.Tk()
root.title("Relógio Digital")
root.geometry("300x100") # Define o número da Janela
root.config(bg="black") # Define a cor do fundo da Janela
#root.resizable(False, False)
root.resizable(True, False)
root.attributes('-alpha', 0.7)

imagem = Image.open("relogio.jpg")  # Substitua "icone.png" pelo caminho da sua imagem
photo_image = ImageTk.PhotoImage(imagem)

root.iconphoto(True, photo_image)


# 2. Cria um rótulo para exibir a hora
clock_label = tk.Label(
    root,
    font=("Arial", 40, "bold"),
    bg="black",
    fg="lime"
)
clock_label.pack(pady=20) # Centraliza o rótulo na janela

# 3. Define a função que atualiza a hora
def update_time():
    current_time = time.strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    #Agenda a função para rodar novamente após  1000 milissegundos (1 segundo)
    clock_label.after(1000, update_time)




#4. Chama a função para iniciar o relógio
update_time()

# 5. Inicia o loop de eventos da interface gráfica
root.mainloop()    