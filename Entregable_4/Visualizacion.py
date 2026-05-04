import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ventas = pd.read_csv('ventas.csv')
clientes = pd.read_csv('cliente.csv')

pd.set_option('display.max_rows', None)
print(clientes.head())

# ventas por categoría
ventas_categoria = ventas.groupby("categoria")["total"].sum()
ventas_categoria.plot(kind="bar")
#plt.title("Ventas por categoría")
#plt.show()


# metodo de pago
sns.countplot(data=ventas, x="metodo_pago")
#plt.title("Método de Pago")
#plt.show()

# relacion salario vs puntaje
sns.scatterplot(data=clientes, x="salario", y="puntaje")
#plt.title("Salario vs Puntaje")
plt.show()