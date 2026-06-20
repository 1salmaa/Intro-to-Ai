from sympy import*
MatrixAB = Matrix([[20,30,150] , [550,500,2825]])
MatrixReduced = MatrixAB.rref()
print(MatrixReduced)