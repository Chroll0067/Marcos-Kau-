import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# Funções do aplicativo
def adicionar_tarefa():
    # Coleta os dados do Entry e do Combobox
    tarefa = entrada_tarefa.get()
    categoria = combo_categoria.get()

    # Verifica se os dois campos foram preenchidos
    if tarefa and categoria:
        # Formata o texto e insere no final (tk.END) do Listbox
        item_formatado = f"[{categoria}] {tarefa}"
        listbox_tarefas.insert(tk.END, item_formatado)
        
        # Limpa o campo de texto após adicionar
        entrada_tarefa.delete(0, tk.END)
    else:
        # Mostra um alerta se faltar algo
        messagebox.showwarning("Atenção", "Por favor, preencha a tarefa e escolha uma categoria!")

def remover_tarefa():
    # Obtém o índice do item selecionado no Listbox
    selecionado = listbox_tarefas.curselection()
    
    if selecionado:
        # Deleta o item selecionado
        listbox_tarefas.delete(selecionado)
    else:
        messagebox.showwarning("Atenção", "Selecione uma tarefa na lista para remover!")

# Configuração da Janela Principal
janela = tk.Tk()
janela.title("Gerenciador de Tarefas")
janela.geometry("400x450")
janela.config(padx=20, pady=20)

# --- SEÇÃO DE ENTRADA (Entry e Combobox) ---

tk.Label(janela, text="Nome da Tarefa:").pack(anchor="w")
entrada_tarefa = tk.Entry(janela, width=40)
entrada_tarefa.pack(pady=5)

tk.Label(janela, text="Categoria:").pack(anchor="w")
# O Combobox faz parte do módulo 'ttk' (Themed Tkinter)
categorias_opcoes = ["Trabalho", "Estudos", "Casa", "Lazer", "Urgente"]
combo_categoria = ttk.Combobox(janela, values=categorias_opcoes, state="readonly", width=37)
combo_categoria.pack(pady=5)
combo_categoria.set("Escolha uma categoria") # Texto padrão

# Botão para adicionar
btn_adicionar = tk.Button(janela, text="Adicionar Tarefa", command=adicionar_tarefa, bg="#4CAF50", fg="white")
btn_adicionar.pack(pady=10)

# --- SEÇÃO DA LISTA (Listbox) ---

tk.Label(janela, text="Minhas Tarefas:").pack(anchor="w", pady=(10, 0))

# Criando o Listbox e uma Scrollbar para rolar a lista se ficar muito grande
frame_lista = tk.Frame(janela)
frame_lista.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(frame_lista)
scrollbar.pack(side="right", fill="y")

listbox_tarefas = tk.Listbox(frame_lista, yscrollcommand=scrollbar.set, width=40, height=10)
listbox_tarefas.pack(side="left", fill="both", expand=True)
scrollbar.config(command=listbox_tarefas.yview)

# Botão para remover
btn_remover = tk.Button(janela, text="Resetar", command=remover_tarefa, bg="#6846c5", fg="white")
btn_remover.pack(pady=10)

# Inicia o loop da interface gráfica
janela.mainloop()
