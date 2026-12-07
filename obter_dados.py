"""Obtenção e verificação dos microdados de acidentes da PRF.

Uso:
    python obter_dados.py            # verifica os arquivos já presentes em dados/
    python obter_dados.py --baixar   # tenta baixar os arquivos que faltarem

Os microdados são abertos (Decreto n.º 8.777/2016 e Lei n.º 12.527/2011) e ficam na
página de dados abertos da PRF, seção "Acidentes", opção "Agrupados por ocorrência":
https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf

A PRF hospeda os arquivos no Google Drive e a identificação de cada arquivo muda a cada
republicação, de modo que o download automático pode falhar. Nesse caso o script
informa o endereço e o nome esperado do arquivo, e a verificação por SHA-256 garante
que o arquivo baixado à mão é exatamente o usado neste trabalho.
"""
import argparse
import hashlib
import sys
from pathlib import Path

PASTA = Path(__file__).resolve().parent / "dados"

# Somas de verificação dos arquivos usados no artigo. Se a PRF republicar os dados com
# correções, a soma muda: é por isso que ela fica registrada aqui.
ARQUIVOS = {
    "datatran2023.csv": {
        "sha256": "2e6a9eac714524822fc3150be4d0614e27c7f14aa674520c94e5d2e4089356dd",
        "id_drive": "1-WO3SfNrwwZ5_l7fRTiwBKRw7mi1-HUq",
    },
    "datatran2024.csv": {
        "sha256": "a3b7423cf643acd5de12742f319d5456930b1f105b44df4b81fae560b40af64c",
        "id_drive": "14lB0vqMFkaZj8HZ44b0njYgxs9nAN8KO",
    },
}

PAGINA = ("https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/"
          "dados-abertos-da-prf")


def soma_sha256(caminho, bloco=1 << 20):
    """Calcula o SHA-256 lendo o arquivo em blocos, para não carregá-lo inteiro na memória."""
    digestor = hashlib.sha256()
    with open(caminho, "rb") as arquivo:
        for pedaco in iter(lambda: arquivo.read(bloco), b""):
            digestor.update(pedaco)
    return digestor.hexdigest()


def baixa(id_drive, destino):
    """Tenta baixar um arquivo público do Google Drive. Requer acesso à internet."""
    import urllib.request

    url = (f"https://drive.usercontent.google.com/download?id={id_drive}"
           "&export=download&confirm=t")
    print(f"  baixando de {url}")
    urllib.request.urlretrieve(url, destino)


def main():
    analisador = argparse.ArgumentParser(description=__doc__)
    analisador.add_argument("--baixar", action="store_true",
                            help="tenta baixar os arquivos ausentes")
    argumentos = analisador.parse_args()

    PASTA.mkdir(exist_ok=True)
    problemas = []

    for nome, informacao in ARQUIVOS.items():
        caminho = PASTA / nome
        print(f"\n{nome}")

        if not caminho.exists() and argumentos.baixar:
            try:
                baixa(informacao["id_drive"], caminho)
            except Exception as erro:                      # rede indisponível, link mudado etc.
                print(f"  download falhou: {erro}")

        if not caminho.exists():
            print("  AUSENTE")
            problemas.append(nome)
            continue

        soma = soma_sha256(caminho)
        if soma == informacao["sha256"]:
            print(f"  OK  ({caminho.stat().st_size / 1e6:.1f} MB, SHA-256 confere)")
        else:
            print("  SOMA DIFERENTE da registrada no artigo")
            print(f"    esperado: {informacao['sha256']}")
            print(f"    obtido:   {soma}")
            problemas.append(nome)

    if problemas:
        print(f"\nPendências: {', '.join(problemas)}")
        print(f"Baixe os arquivos em {PAGINA}")
        print('(seção "Acidentes", opção "Agrupados por ocorrência") e salve-os em '
              f"{PASTA} com os nomes acima.")
        return 1

    print("\nOs dois arquivos estão presentes e conferem. "
          "Execute os notebooks na ordem numérica.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
