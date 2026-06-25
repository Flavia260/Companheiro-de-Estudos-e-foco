def iniciar():
    print("[Módulo Som Ambiente] Inicializado e pronto.")

def atuar(acao, alvo):
    if acao == "tocar":
        print(f"Reproduzindo {alvo} para auxiliar no foco.")
    elif acao == "parar":
        print(f"Reprodução de {alvo} interrompida.")