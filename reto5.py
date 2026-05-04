import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


ventas = pd.read_csv("ventas.csv")
clientes = pd.read_csv("cliente.csv")

print(ventas["fecha_venta"].head())

# PREGUNTTA 1
#categorias = ventas.groupby("categoria")["total"].sum()
#print(categorias)

#La categoria de tecnologia es el que genera mas que los demas.

# PREGUNTA 2
canal_ventas = ventas.groupby("canal")["total"].sum()
#print(canal_ventas)
#El canal Online


# PREGUNTA 3
#sns.scatterplot(data=clientes, x="salario", y="puntaje")
#plt.xticks(rotation=45)
#plt.show()

#clientes["salario"] = (
 #   clientes["salario"]
  #  .str.replace(r"[^\d]", "", regex=True)
   # .astype(float)
#)

#clientes["puntaje"] = pd.to_numeric(clientes["puntaje"], errors="coerce")

#client = clientes[["salario", "puntaje"]].corr()
#print(client)

#La correlación entre salario y puntaje es de 0.07, lo que seria una relación prácticamente nula, 
# lo cual nos da a entender que el salario no es determinante en el comportamiento de compra de los clientes.

# PREGUNTA 4
#sns.countplot(data=ventas, x="metodo_pago")
#plt.title("Método de Pago")
#plt.show()
#El metodo de paggo mas utilizado es el Efectivo

# PREGUNTA 5

#top_clientes = (
   # ventas.groupby("id_cliente")["total"]
  #  .sum()
   # .sort_values(ascending=False)
   # .head(5)
#)

#print(top_clientes)

# grafica
#top_clientes.plot(kind="bar")
#plt.title("Top 5 clientes con más compras")
#plt.show()

#Los 5 clientes con mas compras son los clientes con el siguiente id_cliente: 21, 25, 35, 52, 58

# BONUS

# convertir la columna a tipo fecha
ventas["fecha_venta"] = pd.to_datetime(ventas["fecha_venta"], errors="coerce")

# eliminar valores inválidos
ventas = ventas.dropna(subset=["fecha_venta"])

# crear la columna mes
ventas["mes"] = ventas["fecha_venta"].dt.month

# agrupar ventas por mes
ventas_mes = ventas.groupby("mes")["total"].sum().sort_index()
print(ventas_mes)

# gráfica
ventas_mes.plot(kind="bar")
plt.title("Ventas por mes")
plt.xlabel("Mes")
plt.ylabel("Total de ventas")
plt.show()

