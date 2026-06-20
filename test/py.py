from sympy import *

MatrixAB= Matrix([[12,-7,11,-9,5] , [-9,4,-8,7,-3] , [-6 , 11,-7,3,-9] , [4 , -6 , 10, -5, 12]])
#MatrixReduced = MatrixAB.rref()
#print(MatrixReduced)

MatrixAB.col_del(3)
print(MatrixAB)