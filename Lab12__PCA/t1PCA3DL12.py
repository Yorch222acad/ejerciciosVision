import numpy as np
import matplotlib.pyplot as plt

X = [2,4,6,8,10]
Y = [0,1,4,5,7]
Z = [1,3,5,6,8]

media_X = sum(X) / len(X)
media_Y = sum(Y) / len(Y)
media_Z = sum(Z) / len(Z)
print("Media de X:", media_X)
print("Media de Y:", media_Y)
print("Media de Z:", media_Z)

for i in range(len(X)):
    X[i] = X[i] - media_X
for j in range(len(Y)):
    Y[j] = Y[j] - media_Y
for k in range(len(Z)):
    Z[k] = Z[k] - media_Z
print("X centrada:", X)
print("Y centrada:", Y)
print("Z centrada:", Z)

sum_xy = sum_xx = sum_yy = sum_zz = 0

for i in range(len(X)):
    sum_xy = sum_xy + (X[i] * Y[i])
CovXY = sum_xy / (len(X) - 1)
for i in range(len(X)):
    sum_xx = sum_xx + (X[i] * X[i])
CovXX = sum_xx / (len(X) - 1)
for i in range(len(X)):
    sum_yy = sum_yy + (Y[i] * Y[i])
CovYY = sum_yy / (len(Y) - 1)
print("Covarianza:", CovXY)
print("Varianza X:", CovXX)
print("Varianza Y:", CovYY)

Cov = np.array([[CovXX, CovXY], [CovXY, CovYY]])
print("Matriz de covarianza:\n", Cov)

eigenvalues, eigenvectors = np.linalg.eig(Cov)
print("Eigenvalues:\n", eigenvalues)
print("Eigenvectors:\n", eigenvectors)

matriz_XYcentrada = np.array([X, Y])
matriz_XYcentrada = matriz_XYcentrada.T
print("Matriz de datos centrados:\n", matriz_XYcentrada)
eigenvectors_T1 = eigenvectors[:, 0]    # Por ser el primero el mayor eigenvalor
eigenvectors_T1 = eigenvectors_T1.T.reshape(2, 1)
#--------------------------------------------------
eigenvectors_T2 = eigenvectors[:, 1]
eigenvectors_T2 = eigenvectors_T2.T.reshape(2, 1)
print("Eigenvector asociado al mayor eigenvalor:\n", eigenvectors_T1)
matriz_transformada1 = np.dot(matriz_XYcentrada, eigenvectors_T1)
matriz_transformada2 = np.dot(matriz_XYcentrada, eigenvectors_T2)
print("Matriz transformada 1:\n", matriz_transformada1)
print("Matriz transformada 2:\n", matriz_transformada2)
