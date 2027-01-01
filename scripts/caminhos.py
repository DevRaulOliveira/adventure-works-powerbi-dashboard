from pathlib import Path

# Caminho da raiz do projeto em relação ao arquivo
RAIZ = Path(__file__).resolve().parent.parent

DADOS = RAIZ / "data"
DADOS_BRUTOS = DADOS / "raw" 
DADOS_PROCESSADOS = DADOS / "processed"
ARQUIVO_VENDAS = DADOS_BRUTOS / "vendas_adventure_works.xlsx"


if __name__=="__main__":
    for nome, pasta in [
        ("RAIZ", RAIZ),
        ("DADOS", DADOS),
        ("DADOS_BRUTOS", DADOS_BRUTOS),
        ("DADOS_PROCESSADOS", DADOS_PROCESSADOS),
    ]:
        status= "OK" if pasta.is_dir() else "NÃO ENCONTRADA"
        print(f"{nome:15} {status:15} {pasta}")

    print("\nArquivos XLSX em Dados Brutos:")
    for arquivo in sorted(DADOS_BRUTOS.glob("*.xlsx")):
        print(" -", arquivo.name)