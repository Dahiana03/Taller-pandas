import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ventas = pd.read_csv("ventas.csv")
clientes = pd.read_csv("cliente.csv")

#leer solo columnas especificas producto y total
ventas_reducido = pd.read_csv("ventas.csv", usecols=["producto", "total"])
#print(ventas_reducido.head())

#shape para conocer el numero de filas y columnas
#print(ventas.shape)
#print(clientes.shape)

#info para conocer el tipo de datos de cada columna
#print(clientes.info())
#print(ventas.info())

#describe para conocer estadisticas descriptivas de las columnas numericas
#print(ventas.describe())
#print(clientes.describe())

#imprecion de columnas especificas
#print(ventas.total)
#print(clientes.edad)

#indexacion
#ventas.index = ventas.id_venta
#print(ventas.index)