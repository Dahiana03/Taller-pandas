import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ventas = pd.read_csv('ventas.csv')
clientes = pd.read_csv('cliente.csv')

pd.set_option('display.max_rows', None)

#con nulos
#print(clientes)
#print(ventas)

# dropna elimina filas con valores nulos
#clientes_sin_nulos = clientes.dropna()
#print(clientes_sin_nulos)
#ventas_sin_nulos = ventas.dropna()
#print(ventas_sin_nulos)


# fillna reemplaza los valores nulos por un valor específico
#clientes["edad"] = clientes["edad"].fillna(0)
#print(clientes)
#ventas["cantidad"] = ventas["cantidad"].fillna(0)  no cambia nada porque no hay ningun dato nulo
#print(ventas)

# drop_duplicates elimina filas duplicadas, se le debe indicar el subset de columnas para considerar la duplicidad, si no se indica considera todas las columnas y puede no encontrar el duplicado
#clientes = clientes.drop_duplicates(subset=["email", "telefono"])
#print(clientes)

# to_numeric convierte los valores a numéricos, y con errors='coerce' convierte los valores no convertibles a NaN
#clientes["edad"] = pd.to_numeric(clientes["edad"], errors='coerce')
#clientes["salario"] = pd.to_numeric(clientes["salario"], errors='coerce')
#print(clientes)

# str.strip elimina los espacios en blanco al inicio y al final de las cadenas, y str.title convierte la primera letra de cada palabra a mayúscula
#clientes["ciudad"] = clientes["ciudad"].str.strip().str.title()
#clientes["activo"] = clientes["activo"].str.upper()
#print(clientes)

# limpiar y convertir las fechas a formato datetime, con errors='coerce' convierte los valores no convertibles a NaT (Not a Time)
#clientes["fecha_registro"] = pd.to_datetime(clientes["fecha_registro"], errors='coerce')
#ventas["fecha_venta"] = pd.to_datetime(ventas["fecha_venta"], errors='coerce') #no cambia nada porque no hay ningun dato no convertible a fecha
#print(clientes)
#print(ventas)



# crear copia del DataFrame original
clientes_limpio = clientes.copy()

# convertir tipos
clientes_limpio["edad"] = pd.to_numeric(clientes_limpio["edad"], errors='coerce')
clientes_limpio["salario"] = pd.to_numeric(clientes_limpio["salario"], errors='coerce')
clientes_limpio["fecha_registro"] = pd.to_datetime(clientes_limpio["fecha_registro"], errors='coerce')

# limpiar texto
clientes_limpio["ciudad"] = clientes_limpio["ciudad"].str.strip().str.title()
clientes_limpio["activo"] = clientes_limpio["activo"].astype(str).str.upper()

# eliminar duplicados (mejor por email)
clientes_limpio = clientes_limpio.drop_duplicates(subset=["email"])

# eliminar nulos después de limpiar
clientes_limpio = clientes_limpio.dropna()

# guardar como CSV
clientes_limpio.to_csv("clientes_limpio.csv", index=False)

print("copia completa, by kelly zapata")