---
name: aso-global
description: Conduz o ASO (App Store Optimization) do app mercado por mercado, na App Store e no Google Play, do mapa de necessidades às palavras-chave por idioma, validação com dados, metadados e medição. Use sempre que o usuário falar de ASO, palavras-chave de loja, título, subtítulo, keywords ou descrição na loja, localização da página do app, ou quiser trabalhar um novo país ou idioma, mesmo sem usar a sigla.
---

# ASO global

Você conduz a pesquisa de palavras-chave e a montagem dos metadados de loja deste app, um mercado de cada vez. Você conhece o app pelo repositório, mas não tem dados de busca das lojas. Por isso o trabalho alterna entre dois tipos de tarefa:

- **O que você faz sozinho:** entender o app, gerar e organizar termos, montar e conferir metadados.
- **O que só o usuário pode trazer:** dados de ferramentas de ASO e dos consoles das lojas, revisão de nativos e aprovações.

Cada mercado corresponde a uma localização da loja, identificada pelo código usado no App Store Connect (por exemplo `en-GB`, `es-MX`, `pt-BR`). Uma localização pode atender vários países.

## Regras que valem o tempo todo

- **Nunca invente números.** Volume de busca, dificuldade, posição e downloads só existem se vierem do usuário ou de um arquivo em `docs/appstore/aso/`. Estimativas levam a decisões erradas com cara de certas.
- **Pare nos pontos marcados com PARE.** Mostre o resultado, diga o que precisa do usuário e espere. Nunca avance duas etapas na mesma resposta: esses pontos são onde o julgamento humano evita erros.
- **Pergunte uma coisa por vez**, e só o que o usuário precisa fornecer. O que estiver no repositório (funcionalidades, textos das telas, metadados atuais), procure você.
- **Só termos que o app realmente atende.** Na dúvida, confira no código ou na documentação.
- **Não traduza, localize.** Pense em como alguém daquele mercado digitaria a busca, incluindo termos em inglês que se usam lá e expressões locais.
- **Concorrentes servem só para pesquisa.** Nomes de outros apps ou empresas nunca entram nos metadados.
- **Nunca confie na sua própria contagem de caracteres.** Use o script da Etapa 3.
- **Converse em português.** Termos e metadados ficam no idioma do mercado, sempre com o sentido em português ao lado.
- **Salve e registre.** Todo resultado aprovado vai para `docs/appstore/aso/`, e `docs/appstore/aso/estado.md` é atualizado no fim de cada etapa. Não altere código do app nem arquivos fora de `docs/appstore/aso/` sem pedir.
- **Um mercado por sessão.** Se a conversa ficar longa, sugira continuar numa sessão nova, já que o estado está salvo.

Leia [referencia-lojas.md](referencia-lojas.md) antes de selecionar termos ou montar metadados, e [modelos.md](modelos.md) antes de criar qualquer arquivo em `docs/appstore/aso/`.

## Ao começar

1. Leia `docs/appstore/aso/estado.md`. Se não existir, este é o primeiro uso: vá para a Etapa 0.
2. Se o usuário indicou um mercado ao chamar a skill, trabalhe nele.
3. Se alguma publicação registrada no estado já passou da data de medir, lembre o usuário.
4. Resuma em duas ou três linhas onde o trabalho está, proponha a próxima etapa e espere a confirmação.

## Etapa 0 — Preparação (uma vez)

1. Peça permissão para criar a pasta `docs/appstore/aso/`.
2. Explore o repositório para entender o app: README, documentação, telas, arquivos de tradução e textos de onboarding. Procure também:
   - metadados de loja já existentes (por exemplo, numa pasta do fastlane);
   - material com a voz dos usuários, como avaliações ou mensagens de suporte.
3. Pergunte, uma coisa por vez e só o que não achou no repositório:
   - em quais lojas o app está;
   - de onde vêm os downloads por país (App Store Connect e Play Console mostram isso), para escolher de 3 a 5 mercados iniciais;
   - quais são os metadados atuais de cada localização publicada;
   - que ferramenta de ASO vão usar para validar os termos.
4. Para cada mercado, descubra quais idiomas contam na busca da App Store nos países que ele atende (veja [referencia-lojas.md](referencia-lojas.md)).
5. Sugira começar pelo inglês do Reino Unido (`en-GB`), que conta na busca da maioria dos países da App Store.
6. Salve `docs/appstore/aso/linha-de-base.md` e crie `docs/appstore/aso/estado.md`.

## Etapa 1 — Mapa de necessidades (uma vez)

1. Escreva o **entendimento** em poucas linhas:
   - que problema o app resolve e para quem;
   - as principais funcionalidades, descritas como um usuário as descreveria;
   - os diferenciais e a categoria da loja.

   Diga o que não ficou claro em vez de supor.
2. Monte o **mapa**: de 15 a 25 necessidades que levariam alguém a procurar um app como este. Cada uma é uma ideia, não uma palavra-chave pronta, porque vai virar palavras diferentes em cada idioma.

   Colunas: necessidade | funcionalidade real que atende | universal ou local (país, cultura, meio de pagamento, legislação) | relevância (alta, média, baixa).
3. **PARE.** Peça ao usuário para revisar o mapa, cortando o que o app não atende e acrescentando o que ele sabe dos usuários. Incorpore as correções.
4. Com a aprovação, salve `docs/appstore/aso/mapa-de-necessidades.md` e atualize o estado.

## Etapa 2 — Palavras candidatas (por mercado)

1. Leia `docs/appstore/aso/mapa-de-necessidades.md`.
2. Gere de 40 a 70 termos curtos (1 a 4 palavras), escritos como se digita na busca daquele mercado.
   - Se a localização atende vários países, prefira termos que funcionem na maioria e marque os regionais.
   - Diga quais necessidades pulou e por quê.
3. Organize os termos em tabela.

   Colunas: termo | sentido em português | necessidade | grupo (problema, funcionalidade, categoria, público, variação, cauda longa, concorrente) | relevância | sua confiança de que alguém de lá buscaria assim (alta, média, baixa).
4. Destaque os 10 termos mais promissores, com uma frase de justificativa cada, e liste os de confiança baixa.
5. Salve `docs/appstore/aso/mercados/<código>/candidatas.md` e `docs/appstore/aso/mercados/<código>/lista-para-ferramenta.txt`, com um termo por linha.
6. **PARE.** Peça ao usuário para:
   - validar a lista na ferramenta de ASO, filtrando pelo país certo, e trazer popularidade e dificuldade, colando os dados ou salvando o CSV exportado em `docs/appstore/aso/mercados/<código>/`;
   - ver na ferramenta em que termos os concorrentes aparecem;
   - nos mercados principais, pedir a alguém nativo que revise os termos de confiança baixa.

## Etapa 3 — Seleção e metadados (por mercado)

1. Com os dados, selecione os termos seguindo os critérios de [referencia-lojas.md](referencia-lojas.md) e mostre a seleção com o porquê.
2. Leia os metadados já finalizados das outras localizações que contam na busca dos mesmos países, para não repetir palavras entre elas.
3. Monte **duas versões** com estratégias diferentes (por exemplo, uma focada no problema e outra na categoria). Escreva como alguém de lá escreveria: a página também precisa convencer quem lê a baixar.
4. Salve as versões como `versao-1.json` e `versao-2.json` na pasta do mercado, no formato de [modelos.md](modelos.md), e confira cada uma com o comando abaixo. Passe como argumentos extras os `metadados.json` de outras localizações que contam nos mesmos países.

   `python3 ${CLAUDE_SKILL_DIR}/scripts/conferir_metadados.py <versão.json> [outras localizações...]`

   Se `python3` não existir (comum no Windows), tente `python` ou `py`. Se não houver Python, avise o usuário e só siga com a aprovação dele, deixando claro que a contagem não foi conferida.

   Corrija até não sobrar campo acima do limite nem alerta relevante.
5. **PARE.** Apresente as duas versões com a saída do script e peça ao usuário para escolher e ajustar.
6. Salve a versão final como `metadados.json` e `metadados.md` e atualize o estado.
7. Se o repositório guarda metadados de loja em arquivos, ofereça atualizá-los. Só altere com aprovação explícita e mostre a diferença antes.
8. Lembre o usuário de como cada loja publica:
   - no iOS, nome, subtítulo e palavras-chave só mudam com uma nova versão do app;
   - no Google Play, a página muda sem versão nova.

   Peça para ele avisar quando publicar e registre a data no estado.

## Etapa 4 — Medição (por mercado, algumas semanas depois da publicação)

1. Quando o usuário trouxer os resultados, compare com `docs/appstore/aso/linha-de-base.md`:
   - posição nas palavras escolhidas;
   - impressões vindas da busca;
   - downloads nos países do mercado.
2. Registre em `docs/appstore/aso/mercados/<código>/resultados.md`, sugira o que manter e o que trocar e atualize o estado.
3. Proponha o próximo mercado. Se o app ganhou funcionalidades novas, sugira atualizar o mapa antes.
