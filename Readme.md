
# DOWNSYS

**DOWNSYS** é um projeto experimental de formato de pacote `.downsys`, criado para organizar componentes e configurações de instalação de sistemas.

## Estrutura do pacote

```text
DISCO/
├── cell.apk/
│   └── README.md
├── cell.ipa/
│   └── README.md
└── downsys.config.json
```

## Opções de preservação

O formato prevê três políticas:

- `keep_all`: preservar arquivos, dados e configurações quando suportado.
- `keep_files_and_data`: preservar arquivos e dados quando suportado.
- `clean_install`: instalação limpa, que pode apagar dados existentes.

## Projeto

Formato: `.downsys`

Nome: DOWNSYS

Status: Em desenvolvimento.
