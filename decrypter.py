# decrypter.py

import os

SUFIXO_ATAQUE = ".trancado" 
DIRETORIO_ALVO = "./arquivos_teste/"

def simular_recuperacao(caminho_arquivo_marcado):
    """Remove o sufixo do arquivo para simular a descriptografia."""
    try:
        # 1. Define o caminho original, removendo a "marca" (.trancado).
        # A função .replace() tira a string antiga e não coloca nada no lugar.
        caminho_original = caminho_arquivo_marcado.replace(SUFIXO_ATAQUE, "")
        
        # 2. SIMULAÇÃO DE DESCRIPTOGRAFIA: Renomeia o arquivo de volta ao normal.
        os.rename(caminho_arquivo_marcado, caminho_original)
        
        # Mensagem de confirmação:
        print(f"SIMULADO: Arquivo '{os.path.basename(caminho_arquivo_marcado)}' 'recuperado' para {os.path.basename(caminho_original)}")
        
    except Exception as e:
        print(f"Erro ao processar o arquivo {caminho_arquivo_marcado}: {e}")

def buscar_e_recuperar():
    """Percorre a pasta e aplica a recuperação simulada."""
    print(f"Iniciando simulação de Decrypter no diretório: {DIRETORIO_ALVO}")

    for nome_arquivo in os.listdir(DIRETORIO_ALVO):
        caminho_completo = os.path.join(DIRETORIO_ALVO, nome_arquivo)
        
        # Processa apenas arquivos que TEM a "marca" do ataque.
        if os.path.isfile(caminho_completo) and nome_arquivo.endswith(SUFIXO_ATAQUE):
            simular_recuperacao(caminho_completo)

if __name__ == "__main__":
    buscar_e_recuperar()