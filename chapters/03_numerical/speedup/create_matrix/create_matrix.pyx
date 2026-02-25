cpdef int cython_loop(int n):
    cdef int i
    cdef int j
    cdef int z = 0
    for i in range(n):
        for j in range(n):
            z += i * j * x
        return z