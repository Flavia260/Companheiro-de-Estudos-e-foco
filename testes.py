from assistente import *
import unittest
import torch
import warnings


warnings.filterwarnings("ignore")


AUDIO_POMODORO = "audios/iniciar_pomodoro.wav"
AUDIO_TAREFA = "audios/anotar_tarefa.wav"
AUDIO_SOM = "audios/tocar_chuva.wav"
AUDIO_PESQUISA = "audios/pesquisar_palavra.wav"

class TestesCompanheiroEstudos(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        print("\nIniciando Assistente para a bateria de testes...")
        cls.dispositivo = "cuda:0" if torch.cuda.is_available() else "cpu"
        cls.iniciado, cls.processador, cls.modelo, cls.palavras_de_parada, cls.acoes = iniciar_assistente(cls.dispositivo)
        return super().setUpClass()

    def testar_01_assistente_iniciado(self):
        self.assertTrue(self.iniciado, "Falha: O assistente não iniciou corretamente.")

    def testar_02_comando_pomodoro(self):
        print("\nTestando comando: Iniciar Pomodoro")
        fala_tensor = carregar_fala(AUDIO_POMODORO) 
        
        transcricao = transcrever_fala(self.dispositivo, fala_tensor, self.modelo, self.processador).lower()
        print(f"O que o assistente ouviu: '{transcricao}'")

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        valido, acao, alvo = validar_comando(comando, self.acoes)
        
        if valido: executar_comando(acao, alvo)
        
        self.assertTrue(valido)
        self.assertEqual(acao, "iniciar")
        self.assertIn(alvo, ["pomodoro", "ciclo", "foco"])

    def testar_03_comando_tarefa(self):
        print("\nTestando comando: Anotar Tarefa")
        fala_tensor = carregar_fala(AUDIO_TAREFA)
        
        transcricao = transcrever_fala(self.dispositivo, fala_tensor, self.modelo, self.processador).lower()
        print(f"-> O que o assistente ouviu: '{transcricao}'")

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        valido, acao, alvo = validar_comando(comando, self.acoes)
        
        if valido: executar_comando(acao, alvo)
        
        self.assertTrue(valido)
        self.assertIn(acao, ["anotar"])
        self.assertIn(alvo, ["tarefa", "lembrete"])

    def testar_04_comando_som(self):
        print("\nTestando comando: Tocar Som")
        fala_tensor = carregar_fala(AUDIO_SOM)
        
        transcricao = transcrever_fala(self.dispositivo, fala_tensor, self.modelo, self.processador).lower()
        print(f"-> O que a assistente ouviu: '{transcricao}'")

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        valido, acao, alvo = validar_comando(comando, self.acoes)
        
        if valido: executar_comando(acao, alvo)
        
        self.assertTrue(valido)
        self.assertEqual(acao, "tocar")
        self.assertIn(alvo, ["som", "chuva", "lo-fi", "ruído"])

    def testar_05_comando_pesquisa(self):
        print("\nTestando comando: Pesquisar Termo")
        fala_tensor = carregar_fala(AUDIO_PESQUISA)
        
        transcricao = transcrever_fala(self.dispositivo, fala_tensor, self.modelo, self.processador).lower()
        print(f"-> O que o assistente ouviu: '{transcricao}'")

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        valido, acao, alvo = validar_comando(comando, self.acoes)
        
        if valido: executar_comando(acao, alvo)

        
        self.assertTrue(valido)
        self.assertEqual(acao, "pesquisar")
        self.assertIn(alvo, ["termo", "conceito", "definição", "palavra"])

if __name__ == '__main__':
    unittest.main(verbosity=2)