import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from pdf_utils import extract_text_from_pdf, limpar_texto
from sections import split_sections
from indices import calcular_indices


class LeiturabilidadeApp:
    def __init__(self, root):
        self.root = root.title("Leiturabilidade Dino")
        
        self.btn_open = tk.Button(root, text="Abrir PDF", command=self.abrir_pdf)
        self.btn_open.pack(pady=5)
        
        self.btn_calc = tk.Button(root, text="Calcular Índices", command=self.calcular)
        self.btn_calc.pack(pady=5)
        
        # self.text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=100, height=50)
        self.result_area = tk.Text(root, width=50, height=10, state='disabled')
        # self.text_area.pack(padx=10, pady=10)
        self.result_area.pack(padx=10, pady=10)
        
        self.pdf_text = ""
        self.pdf_path = None
        
    def abrir_pdf(self):
        file_path = filedialog.askopenfilename(filetypes=[("Arquivos PDF", "*.pdf")])
        if not file_path:
            return
        try:
            self.pdf_path = file_path 
            self.pdf_text = extract_text_from_pdf(file_path)
            messagebox.showinfo("Sucesso", "PDF carregado com sucesso")
        except Exception as e:
            messagebox.showerror("Erro", f"Falha: {e}")
            
            
    def calcular(self):
        if not self.pdf_text:
            messagebox.showwarning("Não carregado")
            return
        
        texto_limpo = limpar_texto(self.pdf_text)
        # secoes = split_sections(self.pdf_path, self.pdf_text)
        indices = calcular_indices(texto_limpo)
        
        self.result_area.config(state='normal')
        self.result_area.delete(1.0, tk.END)
        self.result_area.insert(tk.END, "Indices")
        for nome, valor in indices.items():
            self.result_area.insert(tk.END, f"{nome}: {valor}\n")
        self.result_area.config(state='disabled')
        
        # self.text_area.delete(1.0, tk.END)
        # self.text_area.insert(tk.END, "SEÇÕES \n")
        # for nome, conteudo in secoes.items():
        #     self.text_area.insert(tk.END, f"\n{nome}\n{conteudo[:500]}...\n")
            
        # self.text_area.insert(tk.END, "INDICES \n")
        # for nome, valor in indices.items():
        #     self.text_area.insert(tk.END, f"{nome}: {valor}\n")
            
        
if __name__ == "__main__":
    root = tk.Tk()
    app = LeiturabilidadeApp(root)
    root.mainloop()