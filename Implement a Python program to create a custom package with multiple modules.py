def add(a, b):
    return a + b
  def multiply(a, b):
    return a * b
    from MyPackage.addition import add
from MyPackage.multiplication import multiply

print("Addition:", add(10, 5))
print("Multiplication:", multiply(10, 5))
