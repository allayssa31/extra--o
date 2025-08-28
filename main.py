import pandas as pd
import json
from pathlib import Path

DATA_PATH = Path("/home/alice/Downloads/microdados_censo_escolar_2023/data/microdados_ed_basica_2023.csv")
OUTPUT_PATH = Path("output/instituicoes_paraiba.json")

def main():
    cols = [
        "CO_ENTIDADE", "NO_ENTIDADE",
        "CO_UF", "NO_UF", "NO_MUNICIPIO",
        "NO_MESORREGIAO", "NO_MICRORREGIAO",
        "QT_MAT_BAS"
    ]
    df = pd.read_csv(DATA_PATH, sep=";", encoding="latin1", usecols=cols, low_memory=False)

    df_pb = df[df["CO_UF"] == 25].copy()

    for c in ["NO_ENTIDADE", "NO_UF", "NO_MUNICIPIO", "NO_MESORREGIAO", "NO_MICRORREGIAO"]:
        df_pb[c] = df_pb[c].fillna("N/A")
    df_pb["QT_MAT_BAS"] = df_pb["QT_MAT_BAS"].fillna(0).astype(int)

    agrupado = (
        df_pb.groupby(
            ["CO_ENTIDADE", "NO_ENTIDADE", "CO_UF", "NO_UF",
             "NO_MUNICIPIO", "NO_MESORREGIAO", "NO_MICRORREGIAO"],
            as_index=False
        )["QT_MAT_BAS"].sum()
    )

    saida = agrupado.rename(columns={
        "NO_ENTIDADE": "nome_instituicao",
        "QT_MAT_BAS": "quantidade_matriculas",
        "CO_UF": "codigo_uf",
        "NO_UF": "nome_uf",
        "NO_MUNICIPIO": "municipio",
        "NO_MESORREGIAO": "mesorregiao",
        "NO_MICRORREGIAO": "microrregiao"
    })[
        ["nome_instituicao", "quantidade_matriculas",
         "codigo_uf", "nome_uf", "municipio",
         "mesorregiao", "microrregiao"]
    ]

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(saida.to_dict(orient="records"), f, ensure_ascii=False, indent=4)

    print(f"JSON gerado em: {OUTPUT_PATH}")

if __name__ == "__main__":
    main()