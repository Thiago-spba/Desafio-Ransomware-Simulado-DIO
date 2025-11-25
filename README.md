# 🔒 Projeto: Simulação Ética de Ransomware em Python (DIO)

## 🛡️ Propósito e Abordagem Ética

Este projeto foi desenvolvido como parte de um desafio prático em Cibersegurança, com o objetivo principal de **compreender a mecânica interna do Ransomware** e, consequentemente, fortalecer as **estratégias de defesa**.

**Declaração Ética:** O código apresentado abaixo é uma **simulação controlada** que substitui a criptografia real pela simples **renomeação de arquivos** (`os.rename`). Isso garante que o projeto seja totalmente ético, seguro e focado no aprendizado, sem o risco de criar um malware funcional.

## 💻 Processo e Ambiente de Execução

O projeto foi executado no **Terminal Shell (Windows PowerShell)**, utilizando a linguagem Python. É importante notar que o mesmo processo e código são **compatíveis e válidos** em outros ambientes, como **Kali Linux** ou **Terminais Bash/Zsh** (macOS).

### Estrutura do Projeto

O desafio exigiu a criação de uma estrutura básica:

* `encrypter.py`: Código que simula o ataque (renomeia).
* `decrypter.py`: Código que simula a recuperação (reverte o nome).
* `README.md`: Documentação completa (este arquivo).
* `arquivos_teste/`: Subpasta contendo o arquivo alvo (`teste.txt`).

## 🚀 Demonstração de Funcionamento

A conclusão do desafio é comprovada pela execução sequencial dos scripts no Terminal.

### 1. Simulação do Sequestro (`encrypter.py`)

O script percorre a pasta de teste, encontra o arquivo alvo e aplica a "marca" (`.trancado`), simulando o momento da criptografia.

* **Comando Utilizado:** `python encrypter.py`
* **Ação Comprovada:** O arquivo `teste.txt` é renomeado para `teste.txt.trancado`.

![Print do Ataque Ransomware](images/print_1_ataque_ransomware.jpg.jpg)

### 2. Simulação da Recuperação (`decrypter.py`)

Este script simula o uso de uma chave de descriptografia, revertendo a renomeação e restaurando o nome original do arquivo.

* **Comando Utilizado:** `python decrypter.py`
* **Ação Comprovada:** O arquivo `teste.txt.trancado` volta a ser `teste.txt`.

![Print da Recuperação de Sucesso](images/print_2_recuperacao_sucesso.jpg)

## 🎯 Conclusões e Defesas

O maior aprendizado deste desafio é o foco na **prevenção** contra o Ransomware:

1.  **Backups Regulares e Isolados:** É a última e mais importante linha de defesa. Devem ser armazenados em locais offline (desconectados da rede principal).
2.  **Atualizações:** Manter sistemas operacionais e softwares atualizados corrige vulnerabilidades exploradas por atacantes.
3.  **Conscientização:** A educação contínua sobre *phishing* e engenharia social é vital, pois a maioria dos ataques começa com um erro humano.
