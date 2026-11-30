import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox


class CadastroClientes:
    def __init__(self, janela):
        self.janela = janela
        self.conexao = sqlite3.connect("clientes.db")
        self.conexao.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL,
                telefone TEXT NOT NULL
            )
        """)
        self.conexao.commit()

        janela.title("Cadastro de Clientes")
        janela.resizable(False, False)
        painel = ttk.LabelFrame(janela, text="Dados do cliente", padding=16)
        painel.pack(padx=12, pady=12, fill="both", expand=True)
        self.campos = {}
        self.entradas = []

        rotulos = (("nome", "Nome:"), ("email", "E-mail:"), ("telefone", "Telefone:"))
        for linha, (chave, rotulo) in enumerate(rotulos):
            ttk.Label(painel, text=rotulo).grid(row=linha, column=0, sticky="w", pady=6)
            valor = tk.StringVar(master=janela)
            entrada = ttk.Entry(painel, textvariable=valor, width=34)
            entrada.grid(row=linha, column=1, padx=(12, 0), pady=6)
            self.campos[chave] = valor
            self.entradas.append(entrada)

        acoes = ttk.Frame(painel)
        acoes.grid(row=3, column=0, columnspan=2, pady=(14, 0))
        ttk.Button(acoes, text="Salvar", command=self.salvar).pack(side="left", padx=4)
        ttk.Button(acoes, text="Limpar", command=self.limpar).pack(side="left", padx=4)
        janela.protocol("WM_DELETE_WINDOW", self.encerrar)
        self.entradas[0].focus_set()

    def salvar(self):
        dados = tuple(self.campos[chave].get().strip() for chave in ("nome", "email", "telefone"))
        if any(not dado for dado in dados):
            messagebox.showwarning("Cadastro incompleto", "Preencha nome, e-mail e telefone.", parent=self.janela)
            return

        try:
            with self.conexao:
                self.conexao.execute(
                    "INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
                    dados
                )
        except sqlite3.Error as erro:
            messagebox.showerror("Falha ao salvar", str(erro), parent=self.janela)
            return

        messagebox.showinfo("Cadastro realizado", "Os dados do cliente foram gravados.", parent=self.janela)
        self.limpar()

    def limpar(self):
        for valor in self.campos.values():
            valor.set("")
        self.entradas[0].focus_set()

    def encerrar(self):
        self.conexao.close()
        self.janela.destroy()


if __name__ == "__main__":
    janela_principal = tk.Tk()
    aplicativo = CadastroClientes(janela_principal)
    janela_principal.mainloop()
