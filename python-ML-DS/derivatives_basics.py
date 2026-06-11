from sympy import symbols, diff

# f(x,y)=x2+y2
# Define variables
x, y = symbols('x y')

# Define function
f = x**2 + y**2

# Partial derivative w.r.t x
partial_x = diff(f, x)

# Partial derivative w.r.t y
partial_y = diff(f, y)

print("Partial derivative wrt x:")
print(partial_x)

print("\nPartial derivative wrt y:")
print(partial_y)

# f(x,y)=x2+3xy+y2
x, y = symbols('x y')

f = x**2 + 3*x*y + y**2

partial_x = diff(f, x)
partial_y = diff(f, y)

print("df/dx =", partial_x)
print("df/dy =", partial_y)