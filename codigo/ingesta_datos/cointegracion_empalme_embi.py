"""Prueba de cointegración entre el EMBI y el diferencial de tasas en la superposición del empalme.

Superposición: diciembre de 1998 a septiembre de 2001. Diferencial: tasa de préstamos
interfinancieros en dólares del BCRA menos la tasa de fondos federales, en puntos básicos.
Pruebas: ADF en niveles, Engle-Granger (mensual y trimestral) y traza de Johansen (mensual).
Resultados en el Apéndice, sección A.2. Se corre desde la raíz del repositorio.
"""
import warnings

import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import adfuller, coint
from statsmodels.tsa.vector_ar.vecm import coint_johansen

warnings.simplefilter("ignore")
D = "datos/crudos/"
tib = pd.read_csv(D + "empalmes/bcra_tasa_interbancaria_usd_mensual.csv", parse_dates=["Date"],
                  index_col="Date")["tasa_interbancaria_usd"]
fed = pd.read_csv(D + "tasa_fed/FEDFUNDS.csv", parse_dates=["observation_date"],
                  index_col="observation_date")["FEDFUNDS"]
e = pd.read_csv(D + "no_referenciados/embicsv.csv", sep=";", decimal=",")
e["Fecha"] = pd.to_datetime(e["Fecha"], dayfirst=True)
embi = e.set_index("Fecha")["Puntos"].resample("MS").mean()
dif = (tib - fed) * 100

for nombre, frec in [("mensual", "MS"), ("trimestral", "QS")]:
    z = pd.DataFrame({"dif": dif.resample(frec).mean(), "embi": embi.resample(frec).mean()})
    z = z.loc["1998-12-01":"2001-09-30"].dropna()
    t, p, cv = coint(z["embi"], z["dif"], trend="c", autolag="AIC")
    print(f"{nombre}: n = {len(z)}; Engle-Granger t = {t:.2f}, p = {p:.3f}, valor crítico 5% = {cv[1]:.2f}")
    for c in z:
        print(f"  ADF en nivel, {c}: p = {adfuller(z[c], autolag='AIC')[1]:.3f}")
    b, a = np.polyfit(z["dif"], z["embi"], 1)
    print(f"  EMBI = {a:.1f} + {b:.3f} x diferencial")
    if frec == "MS":
        for k in (1, 2):
            j = coint_johansen(z, 0, k)
            print(f"  Johansen, {k} rezago(s) en diferencias: traza r = 0 {j.lr1[0]:.1f} "
                  f"(crítico 5% {j.cvt[0, 1]:.1f}); r <= 1 {j.lr1[1]:.1f} (crítico 5% {j.cvt[1, 1]:.1f})")
