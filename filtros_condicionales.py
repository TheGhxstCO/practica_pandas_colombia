import pandas as pd

data = {
    "Nombre": [
        "Juan Pérez", "Elena Marín", "Carlos Ruiz", "Diana Toro", "Andrés Felipe", "Sofía Acosta", "James Ciro", "Diana Gil", "Diego León", "Sara Ortiz",
        "Luis Ángel", "Naty Lucía", "Hugo Rosado", "Paola Ríos", "Simón Vélez", "Valentina Peréz", "Jorge Elie", "Camila Luz", "Samuel Sol", "Valeria Ari",
        "Ricardo Rey", "Patricia San", "Fernando Joy", "Gloria Esperanza", "Oscar Dorado", "Clara Inés", "Iván Rey", "Beatriz Pin", "Mauricio Alí", "Claudia Sol",
        "Gabriel Jaime", "Adriana Norie", "Alisson Rey", "Sandra Méndez", "Julio Heredia", "Natalia Andrade", "Héctor Augusto", "Yolanda Estela", "Héctor Pablo", "Mónica Lér",
        "Ramiro José", "Tatiana Mercado", "Álvaro Javier", "Lina Fernanda", "Gonzalo Antonio", "Angélica Arrio", "Esteban David", "Silvio Julián", "Roberto Carlos", "Ximena Paz"
    ],
    "Edad": [25, 34, 45, 29, 39, 32, 21, 28, 30, 33, 42, 38, 49, 27, 26, 35, 43, 41, 37, 24, 50, 36, 44, 40, 31, 22, 23, 47, 48, 29, 38, 33, 26, 51, 52, 34, 33, 29, 25, 32, 34, 27, 45, 31, 38, 29, 36, 30, 39, 40],
    "Ciudad": [
        "Medellín", "Bogotá", "Cali", "Medellín", "Barranquilla", "Medellín", "Pereira", "Bucaramanga", "Medellín", "Cali",
        "Bogotá", "Cali", "Medellín", "Pereira", "Barranquilla", "Medellín", "Cali", "Bogotá", "Medellín", "Medellín",
        "Cali", "Barranquilla", "Pereira", "Envigado", "Bucaramanga", "Medellín", "Cali", "Bogotá", "Medellín", "Medellín",
        "Itagüí", "Cali", "Medellín", "Pereira", "Envigado", "Medellín", "Bucaramanga", "Medellín", "Medellín", "Pereira",
        "Bucaramanga", "Medellín", "Medellín", "Medellín", "Itagüí", "Bucaramanga", "Medellín", "Bogotá", "Cali", "Medellín"
    ],
    "Nivel_Estudio": [
        "Pregrado", "Maestría", "Doctorado", "Especialización", "Tecnología", "Especialización", "Pregrado", "Maestría", "Doctorado", "Maestría",
        "Pregrado", "Especialización", "Doctorado", "Maestría", "Pregrado", "Especialización", "Doctorado", "Maestría", "Pregrado", "Especialización",
        "Tecnología", "Maestría", "Doctorado", "Maestría", "Pregrado", "Especialización", "Doctorado", "Maestría", "Pregrado", "Especialización",
        "Doctorado", "Maestría", "Pregrado", "Especialización", "Maestría", "Doctorado", "Maestría", "Pregrado", "Especialización", "Doctorado",
        "Maestría", "Pregrado", "Especialización", "Especialización", "Maestría", "Doctorado", "Pregrado", "Especialización", "Doctorado", "Maestría"
    ],
    "Experiencia_Años": [2, 8, 15, 5, 12, 3, 1, 10, 20, 6, 4, 7, 18, 9, 2, 11, 14, 5, 8, 10, 3, 13, 25, 14, 6, 7, 4, 16, 12, 9, 20, 1, 5, 22, 3, 8, 2, 14, 18, 10, 6, 11, 9, 19, 8, 7, 15, 4, 12, 10],
    "Salario_COP": [
        12000000, 9000000, 4500000, 5600000, 14000000, 4800000, 3200000, 6100000, 22000000, 7000000,
        3800000, 5200000, 10500000, 8300000, 4100000, 7600000, 18000000, 9400000, 3900000, 5500000,
        4300000, 8200000, 15000000, 9700000, 6100000, 5400000, 4700000, 12500000, 8800000, 3000000,
        5600000, 3400000, 6000000, 15500000, 4900000, 7200000, 4700000, 8200000, 5300000, 6200000,
        4300000, 8800000, 9600000, 5400000, 5800000, 6500000, 4000000, 8000000, 4600000, 5700000
    ],
    "Remoto": [
        True, False, False, True, False, True, True, False, True, False,
        True, False, False, True, True, False, False, True, True, False,
        True, False, False, True, False, True, False, False, True, False,
        True, True, False, False, True, True, False, False, True, False,
        True, False, False, True, True, False, True, False, False, True
    ]
}

df = pd.DataFrame(data)

print("1. Altos ingresos (> 10.000.000):")
print(df[df["Salario_COP"] > 10000000])
print("\n2. Sede principal: Medellín")
print(df[df["Ciudad"] == "Medellín"])  
print("\n3. Experiencia sénior (> 15 años):")
print(df[df["Experiencia_Años"] > 15])
print("\n4. Investigación remota (Doctorado y Remoto):")
print(df[(df["Nivel_Estudio"] == "Doctorado") & (df["Remoto"] == True)])
print("\n5. Segmento joven (25 a 30 años):")
print(df[(df["Edad"] >= 25) & (df["Edad"] <= 30)])
print("\n6. Optimización en Bogotá (Salario < 4.000.000 y viven en Bogotá):")
print(df[(df["Salario_COP"] < 4000000) & (df["Ciudad"] == "Bogotá")])
print("\n7. Especialistas Valle (Cali con Especialización):")
print(df[(df["Ciudad"] == "Cali") & (df["Nivel_Estudio"] == "Especialización")])
print("\n8. Altos salarios junior (Experiencia < 5 y salario > 4.000.000):")
print(df[(df["Experiencia_Años"] < 5) & (df["Salario_COP"] > 4000000)])
print("\n9. Nivel técnico (Tecnología o Pregrado):")
print(df[df["Nivel_Estudio"].isin(["Tecnología", "Pregrado"])])
print("\n10. Presencialidad Santander (Bucaramanga y Remoto == False):")
print(df[(df["Ciudad"] == "Bucaramanga") & (df["Remoto"] == False)])
