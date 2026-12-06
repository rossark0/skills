#!/usr/bin/env python3
"""Confere limites de tamanho e repetições nos metadados de loja do app.

Uso:
    python3 conferir_metadados.py <versao.json> [outra-localizacao.json ...]

O primeiro arquivo é o que está sendo conferido. Os demais, opcionais, são os
metadados finais de outras localizações que contam na busca da App Store nos
mesmos países; o script aponta palavras repetidas entre elas.

Sai com código 1 se algum campo passar do limite, e 0 caso contrário.
"""

import json
import re
import sys
import unicodedata

LIMITES = {
    "app_store": {
        "nome": ("caracteres", 30),
        "subtitulo": ("caracteres", 30),
        "palavras_chave": ("bytes", 100),
        "texto_promocional": ("caracteres", 170),
        "descricao": ("caracteres", 4000),
    },
    "google_play": {
        "titulo": ("caracteres", 30),
        "descricao_curta": ("caracteres", 80),
        "descricao_longa": ("caracteres", 4000),
    },
}

# Japonês, chinês e tailandês não separam palavras com espaço.
SEM_ESPACOS = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\u0e00-\u0e7f]")
# Nessas escritas (e no coreano), palavras de dois caracteres são comuns e válidas.
ESCRITA_DENSA = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af\u0e00-\u0e7f]")


def normalizar(texto):
    decomposto = unicodedata.normalize("NFKD", texto or "")
    return "".join(c for c in decomposto if not unicodedata.combining(c)).casefold()


def palavras(texto):
    return {p for p in re.split(r"[\W_]+", normalizar(texto)) if p}


def carregar(caminho):
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (OSError, json.JSONDecodeError) as erro:
        sys.exit(f"Não consegui ler {caminho}: {erro}")


def conferir_limites(dados):
    acima = 0
    for loja, campos in LIMITES.items():
        bloco = dados.get(loja)
        if not bloco:
            continue
        print(f"\n[{loja}]")
        for campo, (unidade, limite) in campos.items():
            if campo not in bloco:
                continue
            texto = bloco[campo] or ""
            n_caracteres = len(texto)
            n_bytes = len(texto.encode("utf-8"))
            medida = n_bytes if unidade == "bytes" else n_caracteres
            if medida <= limite:
                situacao = f"ok, sobram {limite - medida}"
            else:
                situacao = f"PASSOU DO LIMITE em {medida - limite}"
                acima += 1
            print(f"  {campo}: {n_caracteres} caracteres, {n_bytes} bytes "
                  f"(limite de {limite} {unidade}) -> {situacao}")
    return acima


def conferir_palavras_chave(ios):
    campo = ios.get("palavras_chave")
    if campo is None:
        return 0
    alertas = []
    if re.search(r",\s|\s,", campo):
        alertas.append("há espaço junto de vírgula; esse espaço ocupa o limite à toa")
    termos = [t.strip() for t in campo.split(",")]
    if "" in termos:
        alertas.append("há vírgula sobrando (termo vazio)")
    termos = [t for t in termos if t]
    curtos = [t for t in termos if len(t) <= 2 and not ESCRITA_DENSA.search(t)]
    if curtos:
        alertas.append("a Apple pede palavras-chave com mais de dois caracteres: "
                       + ", ".join(curtos))
    vistos, repetidos = set(), []
    for termo in termos:
        chave = normalizar(termo)
        if chave in vistos:
            repetidos.append(termo)
        vistos.add(chave)
    if repetidos:
        alertas.append("termos repetidos no próprio campo: " + ", ".join(repetidos))
    no_nome_ou_subtitulo = palavras(ios.get("nome")) | palavras(ios.get("subtitulo"))
    ja_usadas = sorted(palavras(campo) & no_nome_ou_subtitulo)
    if ja_usadas:
        alertas.append("palavras que já estão no nome ou no subtítulo: " + ", ".join(ja_usadas))
    print("\n[palavras-chave da App Store]")
    for alerta in alertas:
        print(f"  - {alerta}")
    if not alertas:
        print("  sem alertas")
    return len(alertas)


def palavras_indexadas(ios, incluir_nome=True):
    campos = ["subtitulo", "palavras_chave"] + (["nome"] if incluir_nome else [])
    total = set()
    for campo in campos:
        total |= palavras(ios.get(campo))
    return total


def conferir_outras_localizacoes(ios, caminhos):
    if not caminhos:
        return 0
    # As palavras do nome (a marca, por exemplo) ficam de fora: repetir a marca é esperado.
    minhas = palavras_indexadas(ios, incluir_nome=False) - palavras(ios.get("nome"))
    alertas = 0
    print("\n[repetições com outras localizações que contam nos mesmos países]")
    for caminho in caminhos:
        outro = carregar(caminho)
        rotulo = outro.get("mercado") or caminho
        comuns = sorted(minhas & palavras_indexadas(outro.get("app_store") or {}))
        if comuns:
            alertas += 1
            print(f"  - também em {rotulo}: " + ", ".join(comuns))
        else:
            print(f"  - {rotulo}: sem repetições")
    return alertas


def main():
    # No Windows, o console pode usar uma codificação sem suporte a japonês, chinês etc.
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dados = carregar(sys.argv[1])
    print(f"Conferindo {sys.argv[1]} (mercado: {dados.get('mercado', 'não informado')})")
    acima = conferir_limites(dados)
    ios = dados.get("app_store") or {}
    alertas = 0
    if ios:
        alertas += conferir_palavras_chave(ios)
        alertas += conferir_outras_localizacoes(ios, sys.argv[2:])
    if SEM_ESPACOS.search(json.dumps(dados, ensure_ascii=False)):
        print("\nObservação: em idiomas sem espaço entre palavras, como japonês, chinês "
              "e tailandês, a checagem de repetições é aproximada.")
    print(f"\nResultado: {acima} campo(s) acima do limite, {alertas} alerta(s).")
    sys.exit(1 if acima else 0)


if __name__ == "__main__":
    main()
