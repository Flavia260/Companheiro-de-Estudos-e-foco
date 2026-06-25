from flask import Flask, Response, request, send_from_directory
from nltk import word_tokenize, corpus
from inicializador_modelo import *
from threading import Thread
from transcritor import *
import sounddevice as sd 
import soundfile as sf 
import secrets
import json
import os 
import warnings

import atuador_pomodoro
import atuador_tarefas
import atuador_pesquisa
import atuador_som

warnings.filterwarnings("ignore")

CONFIGURACAO = "config.json"
LINGUAGEM = "portuguese"
TEMPO_GRAVACAO = 5
CAMINHO_AUDIO_FALAS = "temp"

ATUADORES = [
    {
        "alvos": ["pomodoro", "ciclo", "foco"],
        "iniciar": atuador_pomodoro.iniciar,
        "atuar": atuador_pomodoro.atuar
    },
    {
        "alvos": ["tarefa", "lembrete"],
        "iniciar": atuador_tarefas.iniciar,
        "atuar": atuador_tarefas.atuar
    },
    {
        "alvos": ["termo", "conceito", "definição", "palavra"],
        "iniciar": atuador_pesquisa.iniciar,
        "atuar": atuador_pesquisa.atuar   
    },
    {
        "alvos": ["som", "chuva", "lo-fi", "ruído"],
        "iniciar": atuador_som.iniciar,
        "atuar": atuador_som.atuar
    }
]

def iniciar_assistente(dispositivo):
    iniciado, processador, modelo = iniciar_modelo(MODELO, dispositivo)
    
    palavras_de_parada = set(corpus.stopwords.words(LINGUAGEM))
    
    # Correção do encoding e leitura segura do JSON
    with open(CONFIGURACAO, "r", encoding="utf-8") as arquivo_configuracao:
        configuracoes = json.load(arquivo_configuracao)
        acoes = configuracoes["acoes"]
        
    for atuador in ATUADORES:
        atuador["iniciar"]()
            
    return iniciado, processador, modelo, palavras_de_parada, acoes

def capturar_fala():
    print("\nAssistente ouvindo... Fale alguma coisa (5 segundos):")
    fala = sd.rec(int(TEMPO_GRAVACAO * TAXA_AMOSTRAGEM), samplerate=TAXA_AMOSTRAGEM, channels=1)
    sd.wait()
    print("Fala capturada!")
    return fala

def gravar_fala(fala):
    os.makedirs(CAMINHO_AUDIO_FALAS, exist_ok=True)
    
    gravado, arquivo = False, f"{CAMINHO_AUDIO_FALAS}/{secrets.token_hex(16).lower()}.wav"
    
    try:
        sf.write(arquivo, fala, TAXA_AMOSTRAGEM)        
        gravado = True        
    except Exception as e:
        print(f"Ocorreu um erro gravando o audio: {e}")        
    return gravado, arquivo

def processar_transcricao(transcricao, palavras_de_parada):
    tokens = word_tokenize(transcricao)
    
    comando = []
    for token in tokens:
        if token not in palavras_de_parada:
            comando.append(token)
    
    return comando

def validar_comando(comando, acoes):
    valido, acao_encontrada, alvo_encontrado = False, None, None
    
    for acao_configurada in acoes:
        if acao_configurada["nome"] in comando:
            for alvo in acao_configurada["alvos"]:
                if alvo in comando:
                    valido = True
                    acao_encontrada = acao_configurada["nome"]
                    alvo_encontrado = alvo
                    break
        if valido:
            break
            
    return valido, acao_encontrada, alvo_encontrado

def executar_comando(acao, alvo):
    for atuador in ATUADORES:
        if alvo in atuador["alvos"]:
            atuacao = Thread(target=atuador["atuar"], args=[acao, alvo])
            atuacao.start()
            return 

if __name__ == "__main__":
    dispositivo = "cuda:0" if torch.cuda.is_available() else "cpu"
    
    iniciado, processador, modelo, palavras_de_parada, acoes = iniciar_assistente(dispositivo)
    if iniciado:
        print("COMPANHEIRO DE ESTUDOS INICIADO!")
        while True:
            fala = capturar_fala()
            gravado, arquivo = gravar_fala(fala)
            if gravado:
                
                fala_tensor, _ = torchaudio.load(arquivo)
                transcricao = transcrever_fala(dispositivo, fala_tensor.squeeze(), modelo, processador)
                transcricao = transcricao.lower()
                
                print(f"Transcrição bruta: {transcricao}")
                
                comando = processar_transcricao(transcricao, palavras_de_parada)
                print(f"Tokens processados: {comando}")
                
                valido, acao, alvo = validar_comando(comando, acoes)
                if valido:
                    print(f"> Comando válido identificado: Ação=[{acao}] Alvo=[{alvo}]")
                    executar_comando(acao, alvo)
                else:
                    print("> Comando inválido ou não reconhecido no config.json")
    else:
        print("Não foi possível iniciar o assistente")