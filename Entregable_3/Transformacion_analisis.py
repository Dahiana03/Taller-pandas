import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ventas = pd.read_csv('ventas.csv')
clientes = pd.read_csv('cliente.csv')

pd.set_option('display.max_rows', None)


# .loc y .iloc
ventas.loc[0:5, ["producto", "total"]] #trae 6 filas
ventas.iloc[0:5, 0:3] # trae 5, no incluye el ultimo
#print(ventas.loc[0:5, ["producto", "total"]])
#print(ventas.iloc[0:5, 0:3])

# .groupby()
total_ventas = ventas.groupby("categoria")["total"].sum() # no la entiendo, no se si esta mal escrito pero el total aparece como una fila
totals_v = ventas.groupby("categoria")[["total"]].sum()
#print(total_ventas)
#print(totals_v)

# split y combine
grupo = ventas.groupby("canal")
ventas_online = grupo.get_group("Online")
#print(ventas_online.head())

# merge()
df = pd.merge(ventas, clientes, on="id_cliente")
#print(df.head())

# concat() este los une por índice (no respeta relaciones) y 
# merge une por clave (id_cliente) es mas adecuado para este tipo de casos
df_total = pd.concat([ventas, clientes])
print(df_total.head())