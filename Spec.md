
# DOWNSYS - Especificação

## 1. Identificação

- Nome: DOWNSYS
- Extensão: `.downsys`
- Tipo: formato experimental de pacote.

## 2. Estrutura

Todo pacote DOWNSYS utiliza uma pasta chamada `DISCO`.

```text
DISCO/
├── cell.apk/
│   └── README.md
├── cell.ipa/
│   └── README.md
└── downsys.config.json
```

## 3. Políticas de preservação

| Código | Comportamento desejado |
|---|---|
| keep_all | Preservar arquivos, dados e configurações |
| keep_files_and_data | Preservar arquivos e dados |
| clean_install | Instalação limpa |

As políticas são declarações. A execução depende de um instalador oficial e compatível com a plataforma.

## 4. Compatibilidade

- Android: depende dos mecanismos oficiais de atualização.
- iOS: atualizações do sistema são controladas pela Apple.


## 6. Estado

Versão: 0.1  
Status: Experimental.
