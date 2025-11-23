import numpy as np
import matplotlib.pyplot as plt

X = [4,8,13,7]
Y = [11,4,5,14]

#================ Centrado de datos =========================

# Obtener la media de los datos --{=>
media_X = sum(X) / len(X)
media_Y = sum(Y) / len(Y)
print("Media de X:", media_X)
print("Media de Y:", media_Y)
#<=}-- Centrar los datos restando la media a cada valor --{=>
for i in range(len(X)):
    X[i] = X[i] - media_X
for j in range(len(Y)):
    Y[j] = Y[j] - media_Y
print("X centrada:", X)
print("Y centrada:", Y)
#<=}---

#================ Matriz de covarianza =========================

# Calculo covarianzas --{=>
sum_xy = sum_xx = sum_yy = 0
for i in range(len(X)):
    sum_xy = sum_xy + (X[i] * Y[i])
CovXY = sum_xy / (len(X) - 1)
#--------------------------------------
for i in range(len(X)):
    sum_xx = sum_xx + (X[i] * X[i])
CovXX = sum_xx / (len(X) - 1)
#--------------------------------------
for i in range(len(X)):
    sum_yy = sum_yy + (Y[i] * Y[i])
CovYY = sum_yy / (len(Y) - 1)
#
print("Covarianza:", CovXY)
print("Varianza X:", CovXX)
print("Varianza Y:", CovYY)
#<=}-- Matriz de covarianza --{=>
Cov = np.array([[CovXX, CovXY], [CovXY, CovYY]])
print("Matriz de covarianza:\n", Cov)
#<=}-- 

#============ Cálculo Eigenvalores/Eigenvectores ===================

eigenvalues, eigenvectors = np.linalg.eig(Cov)
print("Eigenvalues:\n", eigenvalues)
print("Eigenvectors:\n", eigenvectors)

#============ Cálculo Eigenvalores/Eigenvectores ===================

matriz_XYcentrada = np.array([X, Y])
matriz_XYcentrada = matriz_XYcentrada.T # Importante para que no sea correlación
print("Matriz de datos centrados:\n", matriz_XYcentrada)
eigenvectors_T1 = eigenvectors[:, 1]
eigenvectors_T1 = eigenvectors_T1.T.reshape(2, 1)
#-------------------------------------------------------------------------------------
eigenvectors_T2 = eigenvectors[:, 0]        
eigenvectors_T2 = eigenvectors_T2.T.reshape(2, 1)
#
print("Eigenvector asociado al mayor eigenvalor:\n", eigenvectors_T1)
matriz_transformada1 = np.dot(matriz_XYcentrada, eigenvectors_T1)
#->Línea que pasa por el origen con mayor representación de los datos
matriz_transformada2 = np.dot(matriz_XYcentrada, eigenvectors_T2)
#->Línea que pasa por el origen perpendicular a la anterior
#  Representa lo que la primera línea no representa
print("Matriz transformada 1:\n", matriz_transformada1)
print("Matriz transformada 2:\n", matriz_transformada2)
