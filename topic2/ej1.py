import sympy as sp
x, y = sp.symbols('x y')

f = (x**3) - (3*x*(y**2))

dfdx = f.diff(x)
dfdy = f.diff(y)

eqs = [sp.Eq(dfdx, 0), sp.Eq(dfdy, 0)]
ptos_criticos = sp.solve(eqs, [x, y])

H = sp.hessian(f, [x, y])
for pt in ptos_criticos:
	H_pt = H.subs({x: pt[0], y: pt[1]})
	print(f'Point to evaluate: {pt}')
	print(f'Nabla(f){pt} = {H_pt}')