from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent
DATA, OUT = ROOT, ROOT
OUT.mkdir(exist_ok=True)
def preparar_ventas():
    v = pd.read_csv(DATA / "ventas.csv", encoding="utf-8")
    p = pd.read_excel(DATA / "productos.xlsx", engine="openpyxl")
    v["id_producto"] = pd.to_numeric(v["id_producto"], errors="raise").astype("Int64")
    v["cantidad"] = pd.to_numeric(v["cantidad"], errors="coerce")
    v["fecha"] = pd.to_datetime(v["fecha"], errors="coerce")
    p["id_producto"] = pd.to_numeric(p["id_producto"], errors="raise").astype("Int64")
    p["precio_unitario"] = pd.to_numeric(p["precio_unitario"], errors="coerce")
    v = v.drop_duplicates().dropna(subset=["id_producto","cantidad","fecha"])
    p = p.drop_duplicates(subset=["id_producto"], keep="last").dropna(subset=["id_producto","nombre_producto","precio_unitario"])
    out = v.merge(p,on="id_producto",how="left",validate="many_to_one",indicator=True)
    faltan = out.loc[out["_merge"]!="both","id_producto"].unique()
    if len(faltan): raise ValueError(f"Productos sin catálogo: {faltan.tolist()}")
    out = out.drop(columns="_merge")
    out["cantidad"] = out["cantidad"].astype("int64")
    out["total_venta"] = out["cantidad"] * out["precio_unitario"]
    out = out[["id_producto","nombre_producto","cantidad","fecha","precio_unitario","total_venta"]]
    if out[["id_producto","cantidad","fecha","precio_unitario","total_venta"]].isna().any().any():
        raise ValueError("El resultado tiene nulos en campos críticos")
    out.to_parquet(OUT/"ventas_limpias.parquet",index=False)
    return out
if __name__=="__main__":
    df=preparar_ventas()
    print(f"Filas finales: {len(df)}")
    print(df.head())

