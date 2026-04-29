import tkinter as tk
#Crear janela
janela = tk.Tk()
janela.title("Meu contador")

contador = 0

#função de soma
def somar():
    global contador
    contador += 1
    text.config(text=str(contador))

#função para mostrar o numero
text = tk.Label(janela,text="0",font=("Arial",50))
text.pack()

#botão
boton = tk.Button(janela,text="Soma",command=somar)
boton.pack()

janela.mainloop()
