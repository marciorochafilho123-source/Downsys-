
import json
import zipfile
from pathlib import Path

def build_package():
    config_path = Path("DISCO/downsys.config.json")

    if not config_path.exists():
        print("Configuração não encontrada.")
        return

    with open(config_path, encoding="utf-8") as file:
        config = json.load(file)

    if config.get("format") != "downsys":
        print("Formato inválido.")
        return

    with zipfile.ZipFile("meu_pacote.downsys", "w") as package:
        for path in Path("DISCO").rglob("*"):
            if path.is_file():
                package.write(path, path.as_posix())

    print("Pacote criado: meu_pacote.downsys")

if __name__ == "__main__":
    build_package()
