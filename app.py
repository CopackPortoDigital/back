import customtkinter as ctk
import sqlite3 as sq

ctk.set_appearance_mode('dark')

def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()
    
    #apenas exemplo; implementacao de banco de dados posteriormente
    if usuario == 'Copack' and senha == 'Copack1234': 
        resultado_login.configure(text='Login feito com sucesso!',
        text_color='green' )
    else:
        resultado_login.configure(text='Login incorreto! Tente novamente.',
        text_color= 'red')

app = ctk.CTk()
app.title('Copack')
app.geometry('500x500')

#label
label_usuario = ctk.CTkLabel(app,text='Usuário')
label_usuario.pack(pady=10)

#entry
campo_usuario = ctk.CTkEntry(app,placeholder_text='Digite seu usuário')
campo_usuario.pack(pady=10)

#label
label_senha = ctk.CTkLabel(app,text='Senha')
label_senha.pack(pady=10)

#entry
campo_senha = ctk.CTkEntry(app,placeholder_text='Digite sua senha',
show='*')
campo_senha.pack(pady=10)

#button
botao_login = ctk.CTkButton(app,text= 'Login', command=validar_login)
botao_login.pack(pady=10)
#feedback login
resultado_login = ctk.CTkLabel(app,text='')
resultado_login.pack(pady=10)

app.mainloop()

