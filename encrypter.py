# encrypter.py

import os
# A biblioteca 'os' é necessária para a simulação de renomeação.

SUFIXO_ATAQUE = ".trancado" 
DIRETORIO_ALVO = "./arquivos_teste/"

def simular_sequestro(caminho_arquivo):
    """Renomeia o arquivo para simular a criptografia e remoção do original."""
    try:
        caminho_novo = caminho_arquivo + SUFIXO_ATAQUE
        
        # O comando que faz a simulação:
        os.rename(caminho_arquivo, caminho_novo)
        
        # Mensagem de confirmação:
        print(f"SIMULADO: Arquivo '{os.path.basename(caminho_arquivo)}' 'marcado' como {SUFIXO_ATAQUE}")
        
    except Exception as e:
        print(f"Erro ao processar o arquivo {caminho_arquivo}: {e}")

def buscar_e_simular():
    """Percorre a pasta e aplica o sequestro simulado."""
    print(f"Iniciando simulação de Ransomware no diretório: {DIRETORIO_ALVO}")

    # Itera (percorre) todos os itens no diretório de teste.
    for nome_arquivo in os.listdir(DIRETORIO_ALVO):
        caminho_completo = os.path.join(DIRETORIO_ALVO, nome_arquivo)
        
        # Verifica se é um arquivo (ignora pastas) E se ele ainda não foi "marcado".
        if os.path.isfile(caminho_completo) and not nome_arquivo.endswith(SUFIXO_ATAQUE):
            simular_sequestro(caminho_completo)

if __name__ == "__main__":
    buscar_e_simular()