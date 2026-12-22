
import json
import zipfile
import sys
import os

def read_downsys(path):
    if not zipfile.is_zipfile(path):
        print("Arquivo DOWNSYS inválido.")
        return

    with zipfile.ZipFile(path, "r") as package:
        if "DISCO/downsys.config.json" not in package.namelist():
            print("Configuração não encontrada.")
            return

        config = json.loads(
            package.read("DISCO/downsys.config.json")
        )

        if config.get("format") != "downsys":
            print("Formato desconhecido.")
            return

        print("DOWNSYS:", config.get("name"))
        print("Versão:", config.get("version"))
        print("Política:", config["installation"]["default_policy"])
        print("Pacote reconhecido com sucesso!")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        read_downsys(sys.argv[1])
    else:
        print("Uso: python reader.py arquivo.downsys")
