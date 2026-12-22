
# Como testar o DOWNSYS

## Requisitos
- Python 3 instalado.
- Arquivo de pacote DOWNSYS compactado em ZIP.

## Executar o leitor

```bash
python reader.py exemplo.downsys
```

## Resultado esperado

O leitor deve:

1. Verificar se o arquivo é ZIP.
2. Procurar a configuração.
3. Validar o formato DOWNSYS.
4. Mostrar nome e versão.
5. Mostrar a política de preservação.

## Segurança

O leitor não instala aplicativos, não apaga dados e não modifica o sistema operacional.
