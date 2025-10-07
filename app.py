import tkinter as tk
from tkinter import messagebox, ttk
import models

FONT_TITULO = ("Arial", 18)
FONT_TEXTO = ("Arial", 13)

itens_order = []  # Lista temporária de itens do pedido

# --- Funções de navegação ---
def inicio():
    frame_inicio.tkraise()

def sobre():
    frame_sobre.tkraise()

def cad_usuario():
    listar_usuarios()
    frame_cad_usuario.tkraise()

def cad_product():
    listar_produto()
    frame_cad_product.tkraise()
    
def cad_order():
    # Atualizar os combos sempre que abrir o menu
    combo_usuario["values"] = [u.name for u in models.User.select()]
    combo_produto["values"] = [p.productName for p in models.Product.select()]
    listar_orders()
    frame_cad_order.tkraise()

# --- Funções de Usuários ---
def listar_usuarios():
    listbox_usuarios.delete(0, tk.END)
    for user in models.User.select():
        listbox_usuarios.insert(tk.END, f"{user.id} - {user.name} - {user.cpf}")

def cadastrar_usuario():
    nome = entry_nome.get().strip()
    cpf = entry_cpf.get().strip()
    senha = entry_senha.get().strip()

    if not nome or not cpf or not senha:
        messagebox.showwarning("Atenção", "Todos os campos são obrigatórios!")
        return
    if len(cpf) != 11 or not cpf.isdigit():
        messagebox.showwarning("Atenção", "CPF deve ter 11 dígitos numéricos!")
        return

    try:
        models.User.create(name=nome, cpf=cpf, password=senha) 
        messagebox.showinfo("Sucesso", "Usuário cadastrado!")
        listar_usuarios()
        entry_nome.delete(0, tk.END)
        entry_cpf.delete(0, tk.END)
        entry_senha.delete(0, tk.END)
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao cadastrar: {e}")

def excluir_usuario():
    selecionado = listbox_usuarios.curselection()
    if not selecionado:
        messagebox.showwarning("Atenção", "Selecione um usuário para excluir.")
        return
    item = listbox_usuarios.get(selecionado[0])
    user_id = item.split(" - ")[0]
    try:
        user = models.User.get_by_id(user_id) 
        user.delete_instance()
        messagebox.showinfo("Sucesso", "Usuário excluído!")
        listar_usuarios()
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao excluir: {e}")

def editar_usuario():
    selecionado = listbox_usuarios.curselection()
    if not selecionado:
        messagebox.showwarning("Atenção", "Selecione um usuário para editar.")
        return
    item = listbox_usuarios.get(selecionado[0])
    user_id = item.split(" - ")[0]

    try:
        user = models.User.get_by_id(user_id)  
        novo_nome = entry_nome.get().strip()
        novo_cpf = entry_cpf.get().strip()
        nova_senha = entry_senha.get().strip()

        if not novo_nome or not novo_cpf or not nova_senha:
            messagebox.showwarning("Atenção", "Todos os campos são obrigatórios!")
            return

        user.name = novo_nome
        user.cpf = novo_cpf
        user.password = nova_senha
        user.save()
        messagebox.showinfo("Sucesso", "Usuário editado!")
        listar_usuarios()
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao editar: {e}")

def preencher_campos(event):
    selecionado = listbox_usuarios.curselection()
    if not selecionado:
        return
    item = listbox_usuarios.get(selecionado[0])
    partes = item.split(" - ")
    entry_nome.delete(0, tk.END)
    entry_nome.insert(0, partes[1])
    entry_cpf.delete(0, tk.END)
    entry_cpf.insert(0, partes[2])
    entry_senha.delete(0, tk.END)

# --- Funções de Produtos ---
def listar_produto():
    listbox_produtos.delete(0, tk.END)
    for product in models.Product.select():
        listbox_produtos.insert(tk.END, f"{product.id} - {product.productName} - R$ {product.price:.2f}")

def cadastrar_produto():
    productName = entry_productName.get().strip()
    price = entry_productPrice.get().strip()

    if not productName or not price:
        messagebox.showwarning("Atenção", "Todos os campos são obrigatórios!")
        return
    
    try:
        price = float(price)
    except ValueError:
        messagebox.showwarning("Atenção", "Preço deve ser um número válido!")
        return

    try:
        models.Product.create(productName=productName, price=price)
        messagebox.showinfo("Sucesso", "Produto cadastrado com sucesso!")
        listar_produto()
        entry_productName.delete(0, tk.END)  
        entry_productPrice.delete(0, tk.END)
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao cadastrar produto: {e}")

def excluir_produto():
    selecionado = listbox_produtos.curselection()
    if not selecionado:
        messagebox.showwarning("Atenção", "Selecione um produto para excluir.")
        return
    item = listbox_produtos.get(selecionado[0])
    product_id = item.split(" - ")[0]
    
    try:
        product = models.Product.get_by_id(product_id)  
        product.delete_instance()  
        messagebox.showinfo("Sucesso", "Produto excluído!")  
        listar_produto()  
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao excluir: {e}")  

def editar_produto():
    selecionado = listbox_produtos.curselection()
    if not selecionado:
        messagebox.showwarning("Atenção", "Selecione um produto para editar.")
        return
    item = listbox_produtos.get(selecionado[0])
    product_id = item.split(" - ")[0] 

    try:
        produto = models.Product.get_by_id(product_id)
        novo_nome = entry_productName.get().strip()
        novo_preco = entry_productPrice.get().strip()

        if not novo_nome or not novo_preco:
            messagebox.showwarning("Atenção", "Todos os campos são obrigatórios!")
            return

        try:
            novo_preco = float(novo_preco)
        except ValueError:
            messagebox.showwarning("Atenção", "Preço deve ser um número válido!")
            return

        produto.productName = novo_nome
        produto.price = novo_preco
        produto.save()  

        messagebox.showinfo("Sucesso", "Produto editado com sucesso!")
        listar_produto()  
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao editar: {e}") 

# --- Funções de Pedidos ---
def listar_orders():
    listbox_orders.delete(0, tk.END)
    for order in models.Order.select():
        listbox_orders.insert(tk.END, f"Pedido {order.id} - {order.user.name} - Total R$ {order.totalPrice:.2f}")

def adicionar_item_order():
    produto_nome = combo_produto.get()
    quantidade = entry_quantidade.get()
    if not produto_nome or not quantidade:
        messagebox.showwarning("Atenção", "Selecione produto e quantidade!")
        return
    try:
        quantidade = int(quantidade)
        if quantidade <= 0:
            raise ValueError
    except ValueError:
        messagebox.showwarning("Atenção", "Quantidade deve ser número positivo!")
        return
    produto = models.Product.get(models.Product.productName == produto_nome)
    itens_order.append((produto, quantidade))
    listbox_itens.insert(tk.END, f"{quantidade}x {produto.productName} (R$ {produto.price:.2f})")
    combo_produto.set('')
    entry_quantidade.delete(0, tk.END)

def cadastrar_order():
    usuario_nome = combo_usuario.get()
    if not usuario_nome:
        messagebox.showwarning("Atenção", "Selecione um usuário!")
        return
    usuario = models.User.get(models.User.name == usuario_nome)
    if not itens_order:
        messagebox.showwarning("Atenção", "Adicione pelo menos um produto!")
        return
    total = sum(prod.price * qtd for prod, qtd in itens_order)
    pedido = models.Order.create(user=usuario, totalPrice=total)
    for prod, qtd in itens_order:
        models.ProductOrder.create(pedido=pedido, produto=prod, quantidade=qtd)
    messagebox.showinfo("Sucesso", "Pedido cadastrado!")
    listar_orders()
    combo_usuario.set('')
    listbox_itens.delete(0, tk.END)
    itens_order.clear()

# --- Interface ---
janela = tk.Tk()
janela.title("Sistema com Menu e Usuários")
janela.geometry("650x600")

menubar = tk.Menu(janela)
menu_arquivo = tk.Menu(menubar, tearoff=False)
menu_arquivo.add_command(label="Início", command=inicio)
menu_arquivo.add_separator()
menu_arquivo.add_command(label="Sair", command=janela.quit)
menubar.add_cascade(label="Arquivo", menu=menu_arquivo)

menu_cadastro = tk.Menu(menubar, tearoff=False)
menu_cadastro.add_command(label="Usuário", command=cad_usuario)
menu_cadastro.add_separator()
menu_cadastro.add_command(label="Produto", command=cad_product)  
menu_cadastro.add_separator()
menu_cadastro.add_command(label="Pedido", command=cad_order)
menubar.add_cascade(label="Cadastro", menu=menu_cadastro)

menu_sobre = tk.Menu(menubar, tearoff=False)
menu_sobre.add_command(label="Sobre Nós", command=sobre)
menu_sobre.add_separator()
menu_sobre.add_command(label="Versão", command=lambda: messagebox.showinfo("Versão Atual", "Versão 1.0"))
menubar.add_cascade(label="Sobre", menu=menu_sobre)

# --- Frames ---
frame_inicio = tk.Frame(janela)
lb_inicio = tk.Label(frame_inicio, text="Bem-vindo ao Sistema", font=FONT_TITULO)
lb_inicio.pack(pady=30)

frame_sobre = tk.Frame(janela)
lb_sobre = tk.Label(frame_sobre, text="Desenvolvido por:", font=FONT_TITULO)
lb_sobre.pack(pady=20)
lb_nomes = tk.Label(frame_sobre, text="Felipe\nJoao", font=FONT_TEXTO)
lb_nomes.pack(pady=10)

# --- Usuários ---
frame_cad_usuario = tk.Frame(janela, padx=20, pady=10)
lb_titulo = tk.Label(frame_cad_usuario, text="Cadastro de Usuários", font=FONT_TITULO)
lb_titulo.grid(row=0, column=0, columnspan=2, pady=10)

lb_nome = tk.Label(frame_cad_usuario, text="Nome:", font=FONT_TEXTO)
lb_nome.grid(row=1, column=0, sticky="e", padx=5, pady=5)
entry_nome = tk.Entry(frame_cad_usuario, width=30)
entry_nome.grid(row=1, column=1, padx=5, pady=5)

lb_cpf = tk.Label(frame_cad_usuario, text="CPF:", font=FONT_TEXTO)
lb_cpf.grid(row=2, column=0, sticky="e", padx=5, pady=5)
entry_cpf = tk.Entry(frame_cad_usuario, width=30)
entry_cpf.grid(row=2, column=1, padx=5, pady=5)

lb_senha = tk.Label(frame_cad_usuario, text="Senha:", font=FONT_TEXTO)
lb_senha.grid(row=3, column=0, sticky="e", padx=5, pady=5)
entry_senha = tk.Entry(frame_cad_usuario, width=30, show="*")
entry_senha.grid(row=3, column=1, padx=5, pady=5)

listbox_usuarios = tk.Listbox(frame_cad_usuario, width=50, height=8)
listbox_usuarios.grid(row=4, column=0, columnspan=2, pady=10)
listbox_usuarios.bind('<<ListboxSelect>>', preencher_campos)

btn_cadastrar_usuario = tk.Button(frame_cad_usuario, text="Cadastrar", command=cadastrar_usuario)
btn_cadastrar_usuario.grid(row=5, column=0, pady=5, sticky="ew")
btn_editar_usuario = tk.Button(frame_cad_usuario, text="Editar", command=editar_usuario)
btn_editar_usuario.grid(row=5, column=1, pady=5, sticky="ew")
btn_excluir_usuario = tk.Button(frame_cad_usuario, text="Excluir", command=excluir_usuario)
btn_excluir_usuario.grid(row=6, column=0, pady=5, sticky="ew")
btn_listar_usuario = tk.Button(frame_cad_usuario, text="Listar", command=listar_usuarios)
btn_listar_usuario.grid(row=6, column=1, pady=5, sticky="ew")

# --- Produtos ---
frame_cad_product = tk.Frame(janela)
lb_titulo = tk.Label(frame_cad_product,text="Cadastro de produtos", font=FONT_TITULO)
lb_titulo.grid(row=0, column=0, columnspan=2, pady=10)

lb_productName = tk.Label(frame_cad_product, text = "Nome", font=FONT_TEXTO)
lb_productName.grid(row = 1, column = 0, sticky = "e", padx = 5,  pady = 5)
entry_productName = tk.Entry(frame_cad_product, width=30)
entry_productName.grid(row=1, column=1, padx=5, pady=5)

lb_productPrice = tk.Label(frame_cad_product, text = "Preço", font = FONT_TEXTO)
lb_productPrice.grid(row=2, column=0, sticky="e", padx=5, pady=5)
entry_productPrice = tk.Entry(frame_cad_product, width=30)
entry_productPrice.grid(row=2, column=1, padx=5, pady=5)

listbox_produtos = tk.Listbox(frame_cad_product, width=50, height=8)
listbox_produtos.grid(row=4, column=0, columnspan=2, pady=10)

btn_cadastrar_produto = tk.Button(frame_cad_product, text="Cadastrar Produto", command=cadastrar_produto)
btn_cadastrar_produto.grid(row=5, column=0, pady=5, sticky="ew")
btn_excluir_produto = tk.Button(frame_cad_product, text="Excluir", command=excluir_produto)
btn_excluir_produto.grid(row=5, column=1, pady=5, sticky="ew")
btn_editar_produto = tk.Button(frame_cad_product, text="Editar", command=editar_produto)
btn_editar_produto.grid(row=5, column=2, pady=5, sticky="ew")

# --- Pedidos ---
frame_cad_order = tk.Frame(janela, padx=20, pady=10)
lb_titulo_order = tk.Label(frame_cad_order, text="Cadastro de Pedido", font=FONT_TITULO)
lb_titulo_order.grid(row=0, column=0, columnspan=2, pady=10)

lb_usuario = tk.Label(frame_cad_order, text="Usuário:", font=FONT_TEXTO)
lb_usuario.grid(row=1, column=0, sticky="e", padx=5, pady=5)
combo_usuario = ttk.Combobox(frame_cad_order, width=28)
combo_usuario.grid(row=1, column=1, padx=5, pady=5)

lb_produto = tk.Label(frame_cad_order, text="Produto:", font=FONT_TEXTO)
lb_produto.grid(row=2, column=0, sticky="e", padx=5, pady=5)
combo_produto = ttk.Combobox(frame_cad_order, width=28)
combo_produto.grid(row=2, column=1, padx=5, pady=5)

lb_quantidade = tk.Label(frame_cad_order, text="Quantidade:", font=FONT_TEXTO)
lb_quantidade.grid(row=3, column=0, sticky="e", padx=5, pady=5)
entry_quantidade = tk.Entry(frame_cad_order, width=30)
entry_quantidade.grid(row=3, column=1, padx=5, pady=5)

btn_add_item = tk.Button(frame_cad_order, text="Adicionar Item", command=adicionar_item_order)
btn_add_item.grid(row=4, column=0, columnspan=2, pady=5, sticky="ew")

listbox_itens = tk.Listbox(frame_cad_order, width=50, height=6)
listbox_itens.grid(row=5, column=0, columnspan=2, pady=10)

btn_cadastrar_order = tk.Button(frame_cad_order, text="Cadastrar Pedido", command=cadastrar_order)
btn_cadastrar_order.grid(row=6, column=0, columnspan=2, pady=5, sticky="ew")

listbox_orders = tk.Listbox(frame_cad_order, width=50, height=6)
listbox_orders.grid(row=7, column=0, columnspan=2, pady=10)

btn_listar_orders = tk.Button(frame_cad_order, text="Listar Pedidos", command=listar_orders)
btn_listar_orders.grid(row=8, column=0, columnspan=2, pady=5, sticky="ew")

# --- Layout inicial ---
frame_inicio.grid(row=0, column=0, sticky="nesw")
frame_sobre.grid(row=0, column=0, sticky="nesw")
frame_cad_usuario.grid(row=0, column=0, sticky="nesw")
frame_cad_product.grid(row=0, column=0, sticky="nesw")
frame_cad_order.grid(row=0, column=0, sticky="nesw")

frame_inicio.tkraise()
janela.config(menu=menubar)
janela.mainloop()