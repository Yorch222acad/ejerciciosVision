import numpy as np
import matplotlib.pyplot as plt

#PuntoA = 1,2
#PuntoB = 3,4
#División por dimensión:
A = [1,3]
B = [2,4]

#================ Centrado de datos =========================

# Obtener la media de los datos --{=>
media_A = sum(A) / len(A)
media_B = sum(B) / len(B)
print("Media de A:", media_A)
print("Media de B:", media_B)
#<=}-- Centrar los datos restando la media a cada valor --{=>
for i in range(len(A)):
    A[i] = A[i] - media_A
for j in range(len(B)):
    B[j] = B[j] - media_B
print("A centrada:", A)
print("B centrada:", B)
#<=}---

#================ Matriz de covarianza =========================

# Calculo covarianzas --{=>
sum_ab = sum_aa = sum_bb = 0
for i in range(len(A)):
    sum_ab = sum_ab + (A[i] * B[i])
CovAB = sum_ab / (len(A) - 1)
#--------------------------------------
for i in range(len(A)):
    sum_aa = sum_aa + (A[i] * A[i])
CovAA = sum_aa / (len(A) - 1)
#--------------------------------------
for i in range(len(A)):
    sum_bb = sum_bb + (B[i] * B[i])
CovBB = sum_bb / (len(B) - 1)
#
print("Covarianza:", CovAB)
print("Varianza A:", CovAA)
print("Varianza B:", CovBB)
#<=}-- Matriz de covarianza --{=>
Cov = np.array([[CovAA, CovAB], [CovAB, CovBB]])
print("Matriz de covarianza:\n", Cov)
#<=}-- 

# Dirección = 1,1
