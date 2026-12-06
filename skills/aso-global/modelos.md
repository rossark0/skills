# Modelos dos arquivos em `docs/appstore/aso/`

Use estes formatos para que qualquer sessão futura entenda o que já foi feito.

## Estrutura

```
docs/appstore/aso/
├── estado.md
├── linha-de-base.md
├── mapa-de-necessidades.md
└── mercados/
    └── <código>/                  por exemplo en-GB, es-MX, pt-BR
        ├── candidatas.md
        ├── lista-para-ferramenta.txt
        ├── validacao.csv          dados trazidos pelo usuário (ou validacao.md)
        ├── versao-1.json
        ├── versao-2.json
        ├── metadados.json         versão final
        ├── metadados.md           versão final comentada
        └── resultados.md
```

## estado.md

```markdown
# Estado do ASO

Atualizado em: AAAA-MM-DD
Lojas: App Store, Google Play
Ferramenta de ASO: ...

## Mercados

| Código | Países que atende | Outras localizações que contam na App Store | Última etapa concluída | Próximo passo |
|---|---|---|---|---|
| en-GB | público internacional que busca em inglês | — | 2 (candidatas) | usuário validar na ferramenta |

## Decisões

- AAAA-MM-DD: ...

## Publicações

| Código | Loja | Data | Versão do app | Medir a partir de |
|---|---|---|---|---|
```

## linha-de-base.md

Registre:

- a data da coleta;
- os metadados atuais, por localização e loja;
- se o usuário tiver, as posições atuais nas palavras relevantes;
- se o usuário tiver, os downloads por país.

## mapa-de-necessidades.md

O entendimento aprovado, seguido da tabela da Etapa 1.

## candidatas.md

Registre:

- a tabela da Etapa 2;
- os 10 termos mais promissores, com justificativa;
- os termos de confiança baixa;
- as necessidades puladas.

## versao-N.json e metadados.json

```json
{
  "mercado": "en-GB",
  "app_store": {
    "nome": "",
    "subtitulo": "",
    "palavras_chave": "",
    "texto_promocional": ""
  },
  "google_play": {
    "titulo": "",
    "descricao_curta": "",
    "descricao_longa": ""
  }
}
```

Omita a loja em que o app não está. `texto_promocional` e `app_store.descricao` são opcionais.

## metadados.md

Para cada campo, registre:

- o texto final;
- a contagem mostrada pelo script;
- em uma linha, por que aqueles termos foram escolhidos.

No fim, anote a data e qual versão foi escolhida.

## resultados.md

```markdown
| Termo | Posição antes | Posição depois | Observação |
|---|---|---|---|
```

Abaixo da tabela, registre as impressões vindas da busca e os downloads nos países do mercado, antes e depois, com as datas das medições.
