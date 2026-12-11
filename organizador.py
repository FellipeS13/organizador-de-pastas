import json, shutil
from pathlib import Path

caminho_config = Path(__file__).parent / "config.json"

with open(caminho_config, "r", encoding="utf-8") as arquivo:
    config = json.load(arquivo)



def descobrir_categoria(nome, config):
    sufixo = Path(nome).suffix.lower()
    for chave, extensoes in config.items():
        if(sufixo in extensoes):
            return chave
    return "Outros"



def gerar_nome_livre(destino):
    pasta = destino.parent
    stem = destino.stem
    suffix = destino.suffix
    contador = 1
    while destino.exists():
        nomeNovo = f"{stem}({contador}){suffix}"
        destino = pasta / nomeNovo
        contador+=1
    return destino

def organizar_arquivo(pasta_base, caminho, config):
    if(caminho.is_file()):
        categoria = descobrir_categoria(caminho, config)
        pasta_destino = pasta_base / categoria
        destino = pasta_destino / caminho.name
        pasta_destino.mkdir(parents=True, exist_ok=True)
        destino = gerar_nome_livre(destino)

        shutil.move(str(caminho), str(destino))
        return "Arquivo Movido com Sucesso"
    return "ignorado"


if __name__ == "__main__":
    def organizar_pasta(pasta_base, config):
        for item in list(pasta_base.iterdir()):
            print(organizar_arquivo(pasta_base, Path(item), config))
    organizar_pasta(Path("pasta_teste"), config)
    