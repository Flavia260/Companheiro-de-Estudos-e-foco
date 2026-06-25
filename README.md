# 🎧 O Companheiro de Estudos e Foco (Assistente Virtual por Voz)

> Projeto desenvolvido como critério de avaliação da disciplina de **Inteligência Artificial** do curso de Bacharelado em Sistemas de Informação do **IFBA (Campus Vitória da Conquista)**, sob orientação do professor **Luis Paulo da Silva Carvalho**.

---

## 📌 Sobre o Projeto

O **Companheiro de Estudos e Foco** é um assistente virtual capaz de auxiliar estudantes, através de comandos de voz captados em tempo real pelo microfone, a otimizar a concentração e a gerenciar a produtividade durante sessões de estudo.

Cumprindo rigorosamente os requisitos arquiteturais propostos, o sistema é modularizado e utiliza aprendizado de máquina acústico e processamento de linguagem natural (PLN) para interpretar comandos de forma dinâmica, sem engessar as intenções no código-fonte.

---

## ⚙️ Funcionalidades e Comandos

O assistente foi treinado e mapeado para reconhecer **4 comandos principais** e suas respectivas variações fonéticas:

1. 🍅 **Iniciar Ciclo Pomodoro:** Ativa um cronômetro de foco de 25 minutos.  
   * *Exemplos de voz:* "Assistente, iniciar ciclo pomodoro", "iniciar foco".
2. 📝 **Criar Lembretes de Tarefas:** Registra rápidas anotações para desocupar a memória de curto prazo do estudante.  
   * *Exemplos de voz:* "Anotar tarefa", "notar lembrete".
3. 🌧️ **Reproduzir e Parar Som Ambiente:** Controla faixas de áudio de fundo (chuva, lo-fi, ruído branco) para abafar distrações externas.  
   * *Exemplos de voz:* "Tocar chuva", "tocar som", "parar lo-fi".
4. 🔎 **Pesquisar Definição de Termos:** Realiza consultas rápidas de conceitos na base de dados sem quebrar o ritmo de leitura.  
   * *Exemplos de voz:* "Pesquisar termo", "pesquisar palavra".

---

## 🧠 Arquitetura e Mapeamento Externo (`config.json`)

Uma das premissas fundamentais do sistema é a separação entre a lógica de execução e o mapeamento de intenções. Todas as ações e palavras-alvo aceitas pela inteligência artificial estão externalizadas no arquivo `config.json`. 

Isso permite que novas variações de palavras sejam ensinadas ao assistente apenas editando o arquivo de configuração, sem a necessidade de alterar ou recompilar o código-fonte em Python.

---

## 🛠️ Tecnologias e Bibliotecas Utilizadas

* **Python 3.12:** Linguagem principal do ambiente.
* **PyTorch & Transformers (Hugging Face):** Execução do modelo acústico `Wav2Vec2` treinado para o Português Brasileiro (`lgris/wav2vec2-large-xlsr-open-brazilian-portuguese-v2`).
* **Torchaudio / Sounddevice / Soundfile:** Captura de áudio ao vivo pelo microfone e manipulação de tensores acústicos.
* **NLTK (Natural Language Toolkit):** Tokenização das frases transcritas e remoção de *stop words* do português.
* **Unittest:** Framework nativo utilizado para a bateria de testes automatizados de software.

---

## 🚀 Como Executar o Assistente

1. Certifique-se de ter o Python instalado e o ambiente virtual (`.venv`) ativado.
2. Instale as dependências necessárias:
   ```bash
   pip install -r requirements.txt