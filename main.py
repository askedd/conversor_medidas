import tkinter as tk
from tkinter import ttk, messagebox

# === Função de conversão ===
def converter():
    try:
        valor = float(entrada_valor.get())
    except ValueError:
        messagebox.showerror("Erro", "Digite um valor numérico válido!")
        return

    tipo_ = tipo.get()
    de_ = combo_de.get()
    para_ = combo_para.get()
    resultado = None

    if tipo_ == "Comprimento":
        if de_ == "m" and para_ == "cm": resultado = valor * 100
        elif de_ == "cm" and para_ == "m": resultado = valor / 100
        elif de_ == "km" and para_ == "m": resultado = valor * 1000
        elif de_ == "m" and para_ == "km": resultado = valor / 1000

    elif tipo_ == "Peso":
        if de_ == "kg" and para_ == "g": resultado = valor * 1000
        elif de_ == "g" and para_ == "kg": resultado = valor / 1000
        elif de_ == "kg" and para_ == "lb": resultado = valor * 2.20462
        elif de_ == "lb" and para_ == "kg": resultado = valor / 2.20462

    elif tipo_ == "Temperatura":
        if de_ == "C" and para_ == "F": resultado = (valor * 9/5) + 32
        elif de_ == "F" and para_ == "C": resultado = (valor - 32) * 5/9
        elif de_ == "C" and para_ == "K": resultado = valor + 273.15
        elif de_ == "K" and para_ == "C": resultado = valor - 273.15

    elif tipo_ == "Tempo":
        if de_ == "s" and para_ == "min": resultado = valor / 60
        elif de_ == "min" and para_ == "s": resultado = valor * 60
        elif de_ == "h" and para_ == "min": resultado = valor * 60
        elif de_ == "min" and para_ == "h": resultado = valor / 60

    if resultado is not None:
        label_resultado.config(text=f"Resultado: {resultado:.2f} {para_}")
    else:
        messagebox.showwarning("Conversão inválida", "Essa combinação de unidades não é suportada.")

# === Limpar campos ===
def limpar():
    entrada_valor.delete(0, tk.END)
    combo_de.set("")
    combo_para.set("")
    label_resultado.config(text="Resultado: --")

# === Atualiza unidades quando tipo muda ===
def atualizar_unidades(event):
    tipo_escolhido = tipo.get()
    if tipo_escolhido == "Comprimento":
        unidades = ["m", "cm", "km"]
    elif tipo_escolhido == "Peso":
        unidades = ["kg", "g", "lb"]
    elif tipo_escolhido == "Temperatura":
        unidades = ["C", "F", "K"]
    elif tipo_escolhido == "Tempo":
        unidades = ["s", "min", "h"]
    else:
        unidades = []

    combo_de["values"] = unidades
    combo_para["values"] = unidades
    combo_de.set("")
    combo_para.set("")
    label_resultado.config(text="Resultado: --")  # limpa resultado ao trocar tipo

# === Interface ===
janela = tk.Tk()
janela.title(" Conversor de Unidades")
janela.geometry("400x420")
janela.resizable(False, False)
janela.configure(bg="#1e1e2f")

# Título
tk.Label(janela, text="Conversor de Unidades", font=("Segoe UI", 16, "bold"), fg="#00d4ff", bg="#1e1e2f").pack(pady=15)

# Tipo
frame_tipo = tk.Frame(janela, bg="#1e1e2f")
frame_tipo.pack(pady=5)
tk.Label(frame_tipo, text="Tipo:", bg="#1e1e2f", fg="white").grid(row=0, column=0, padx=5)
tipo = ttk.Combobox(frame_tipo, values=["Comprimento", "Peso", "Temperatura", "Tempo"], state="readonly", width=17)
tipo.grid(row=0, column=1)
tipo.bind("<<ComboboxSelected>>", atualizar_unidades)

# Valor
frame_valor = tk.Frame(janela, bg="#1e1e2f")
frame_valor.pack(pady=10)
tk.Label(frame_valor, text="Valor:", bg="#1e1e2f", fg="white").grid(row=0, column=0, padx=5)
entrada_valor = tk.Entry(frame_valor, width=15)
entrada_valor.grid(row=0, column=1, padx=5)

# Unidades
frame_unidades = tk.Frame(janela, bg="#1e1e2f")
frame_unidades.pack(pady=10)
tk.Label(frame_unidades, text="De:", bg="#1e1e2f", fg="white").grid(row=0, column=0, padx=5)
combo_de = ttk.Combobox(frame_unidades, state="readonly", width=10)
combo_de.grid(row=0, column=1, padx=5)
tk.Label(frame_unidades, text="Para:", bg="#1e1e2f", fg="white").grid(row=0, column=2, padx=5)
combo_para = ttk.Combobox(frame_unidades, state="readonly", width=10)
combo_para.grid(row=0, column=3, padx=5)

# Botões
frame_botoes = tk.Frame(janela, bg="#1e1e2f")
frame_botoes.pack(pady=15)
tk.Button(frame_botoes, text="Converter", bg="#00d4ff", fg="black", font=("Segoe UI", 11, "bold"), width=12, command=converter).grid(row=0, column=0, padx=5)
tk.Button(frame_botoes, text="Limpar", bg="#ff5555", fg="white", font=("Segoe UI", 11, "bold"), width=12, command=limpar).grid(row=0, column=1, padx=5)

# Resultado
label_resultado = tk.Label(janela, text="Resultado: --", font=("Segoe UI", 12, "bold"), fg="#00ff88", bg="#1e1e2f")
label_resultado.pack(pady=10)

# Rodapé
tk.Label(janela, text="Feito por Luiz ®", fg="#888", bg="#1e1e2f", font=("Segoe UI", 9)).pack(side="bottom", pady=5)

janela.mainloop()

