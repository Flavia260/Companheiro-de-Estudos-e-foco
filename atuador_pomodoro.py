def iniciar():
    print("[Módulo Pomodoro] Inicializado e pronto.")

def atuar(acao, alvo):
    if acao == "iniciar":
        print(f"Cronômetro de {alvo} de 25 minutos LIGADO.")
    elif acao == "parar":
        print(f"Cronômetro de {alvo} DESLIGADO.")