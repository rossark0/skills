# Referência das lojas

Limites e regras verificados em 2026. Se o App Store Connect ou o Play Console mostrarem algo diferente, vale o que a loja mostra.

## Limites e peso na busca

| Campo | Chave no JSON | Limite | Conta para a busca? |
|---|---|---|---|
| App Store: nome | `app_store.nome` | 30 caracteres | Sim, com o maior peso |
| App Store: subtítulo | `app_store.subtitulo` | 30 caracteres | Sim |
| App Store: palavras-chave | `app_store.palavras_chave` | 100 bytes | Sim (campo oculto) |
| App Store: texto promocional | `app_store.texto_promocional` | 170 caracteres | Não |
| App Store: descrição | `app_store.descricao` | 4.000 caracteres | Não |
| Google Play: título | `google_play.titulo` | 30 caracteres | Sim |
| Google Play: descrição curta | `google_play.descricao_curta` | 80 caracteres | Sim |
| Google Play: descrição longa | `google_play.descricao_longa` | 4.000 caracteres | Sim |

## App Store

### Campo de palavras-chave

- Separe as palavras por vírgula, sem espaço depois da vírgula.
- A Apple descreve o limite em bytes. Letras acentuadas e alfabetos não latinos ocupam mais de um byte por caractere, então cabem menos caracteres nesses idiomas.
- A Apple pede palavras-chave com mais de dois caracteres.
- O nome do app e o nome da empresa já contam na busca e não precisam ir para esse campo.
- Nomes de outros apps ou empresas não são permitidos.

### Como a busca combina os campos

- A busca combina as palavras do nome, do subtítulo e do campo de palavras-chave. Não repita palavras entre esses campos.
- No campo de palavras-chave, prefira palavras soltas a frases, para multiplicar as combinações.

### Idiomas que contam em cada país

- Cada país considera na busca um idioma padrão e, na maioria dos casos, um ou mais adicionais.
- Não repita palavras entre as localizações que contam no mesmo país. Guias de ASO indicam que as combinações de palavras se formam dentro de cada localização, não entre elas.
- Para saber quais idiomas contam em cada país, use a tabela oficial: https://developer.apple.com/help/app-store-connect/reference/app-information/app-store-localizations
- Se tiver acesso à web, consulte a tabela; se não, peça ao usuário para conferir.
- Padrões vistos na tabela em 2026:
  - o inglês do Reino Unido é idioma padrão ou adicional na maioria dos países;
  - o espanhol do México é o padrão de quase toda a América Latina hispânica.

### Publicação

- Nome, subtítulo e palavras-chave só mudam junto com uma nova versão do app.
- O texto promocional muda a qualquer momento.
- A descrição não conta para a busca da App Store: escreva para convencer, não para ranquear.

## Google Play

- Título, descrição curta e descrição longa contam para a busca.
- Use os termos principais de forma natural na descrição longa. O Google Play não permite repetição excessiva de palavras-chave.
- A página da loja pode ser alterada sem lançar uma versão nova do app.
- Nomes de outros apps também ficam de fora dos metadados.

## Critérios de seleção

- Primeiro, relevância alta com procura razoável.
- Se o app é pouco conhecido no mercado, termos específicos e menos disputados vêm antes dos genéricos, que costumam ser dominados por apps grandes.
- Os termos mais fortes vão nos campos de maior peso:
  - no iOS, nome e subtítulo;
  - no Google Play, título e descrição curta.
- Num mercado que já traz downloads, preserve as palavras que já geram tráfego.
