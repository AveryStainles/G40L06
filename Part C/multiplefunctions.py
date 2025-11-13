
sum_num = lambda a, b : a + b
prod_num = lambda a, b : a * b
diff_num = lambda a, b : abs(a - b)

def run_lambdas(a, b, c, d):
    return abs(diff_num(prod_num(sum_num(a, b), c), d))

print(run_lambdas(1, 2, 3, 11))