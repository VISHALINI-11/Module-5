import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
import ast
arr=np.array(ast.literal_eval(input())).reshape(-1,3)
print(arr)
print(np.sum(arr[:,-1]))
