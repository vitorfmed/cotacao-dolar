# AwesomeAPI
# https://economia.awesomeapi.com.br/json/last/USD-BRL

#JSON
{
  "USDBRL": {
    "code": "USD",
    "codein": "BRL",
    "name": "Dólar Americano/Real Brasileiro",
    "high": "5.42",
    "low": "5.35",
    "varBid": "0.03",
    "pctChange": "0.55",
  }
}

import requests
from datetime import datetime
import tkinter as tk
from tkinter import messagebox

# --- Função para consultar a cotação ---
def cot_dolar():
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"

    try:
        resp = requests.get(url)
        dados = resp.json()
        dolar = dados["USDBRL"]

        nome = dolar["name"]
        alta = dolar["high"]
        baixa = dolar["low"]
        atual = dolar["bid"]
        variacao = dolar["pctChange"]
        data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        resultado = (
            f"{nome}\n\n"
            f"Valor atual: R$ {atual}\n"
            f"Alta: R$ {alta}\n"
            f"Baixa: R$ {baixa}\n"
            f"Variação: {variacao}%\n\n"
            f"Atualizado em: {data}"
        )

        label_resultado.config(text=resultado)

    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao consultar a cotação:\n{e}")

janela = tk.Tk()
janela.title("Cotação do Dólar")
janela.geometry("360x370")
janela.resizable(False, False)
janela.config(background="#f0f0f0")

titulo = tk.Label(
    janela,
    text = "Consulta de Cotação",
    font = ("Arial", 22, "bold"),
    background = "#f0f0f0"
)
titulo.pack(pady = 10)

botao = tk.Button(
    janela,
    text = "CONSULTAR",
    command = cot_dolar,
    font = ("Arial", 11),
    background = "#4CAF50",
    fg = "white",
    relief = "raised",
    bd = 3,
    width = 20
)
botao.pack(pady = 10)

label_resultado = tk.Label(
    janela,
    text = "Clique no botão para consultar a cotação.",
    font = ("Arial", 11),
    background = "#f0f0f0",
    justify = "left"
)
label_resultado.pack(padx = 10, pady = 20)

rodape = tk.Label(
    janela,
    text = "Desenvolvido por VM",
    font = ("Arial", 9),
    background = "#f0f0f0",
    foreground = "gray"
)
rodape.pack(side = "bottom", pady = 5)

janela.mainloop()
