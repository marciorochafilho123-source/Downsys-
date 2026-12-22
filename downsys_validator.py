
import json
import zipfile

def validate(path):
    try:
        with zipfile.ZipFile(path, "r") as package:
            files = package.namelist()

            required = [
                "DISCO/downsys.config.json",
                "DISCO/cell.apk/README.md",
                "DISCO/cell.ipa/README.md"
            ]

            for item in required:
                if item not in files:
                    print("Arquivo ausente:", item)
                    return False

            config = json.loads(
                package.read("DISCO/downsys.config.json")
            )

            if config.get("format") != "downsys":
                print("Formato inválido.")
                return False

            print("Pacote DOWNSYS válido!")
            return True

    except (zipfile.BadZipFile, json.JSONDecodeError, OSError):
        print("Não foi possível validar o pacote.")
        return False

if __name__ == "__main__":
    validate("meu_pacote.downsys")

