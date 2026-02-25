import numpy as np
from numba import njit


def create_matrix_python_ij(n: int) -> list[list[int]]:
    mat = [[0] * n] * n
    for i in range(n):
        for j in range(n):
            mat[j][i] = i * j
    return mat


def create_matrix_python_ji(n: int) -> list[list[int]]:
    mat = [[0] * n] * n
    for i in range(n):
        for j in range(n):
            mat[i][j] = i * j
    return mat


def create_matrix_numpy_ij(n: int) -> np.ndarray:
    mat = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            mat[i, j] = i * j
    return mat


def create_matrix_numpy_ji(n: int) -> np.ndarray:
    mat = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            mat[j, i] = i * j
    return mat


def create_matrix_numpy_func(n: int) -> np.ndarray:
    ij_func = lambda i,j: i * j
    mat = np.fromfunction(ij_func, (n, n))
    return mat


@njit
def create_matrix_numba_ij(n: int) -> np.ndarray:
    mat = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            mat[i, j] = i * j
    return mat


@njit
def create_matrix_numba_ji(n: int) -> np.ndarray:
    mat = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            mat[j, i] = i * j
    return mat


