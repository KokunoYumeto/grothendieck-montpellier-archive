"""Exact coefficient controls for the nonfaithful quasi-quadratic example."""
import json

# Bits index the monomials 1,e,f,ef in F_2[e,f]/(e^2,f^2).
def mul(x, y):
    out = 0
    for i in range(4):
        for j in range(4):
            if (x >> i) & 1 and (y >> j) & 1 and not (i & j):
                out ^= 1 << (i | j)
    return out

def scalar(x):
    return x & 1

checks = 0
for a in range(16):
    assert mul(a, a) == scalar(a)
    checks += 1
    for x in range(2):
        assert scalar(a) * x == mul(mul(a, a), x)
        checks += 1
for x in range(2):
    for y in range(2):
        assert (x ^ y) ^ x ^ y == 0
        assert x * y == mul(x, y)
        checks += 2
I = {a for a in range(16) if scalar(a) == 0}
assert all(mul(a, a) == 0 for a in I)
checks += len(I)
I_products = {mul(x, y) for x in I for y in I}
assert I_products == {0, 8}
assert mul(2, 4) == 8 != 0
checks += 2
J = {0, 2, 8, 10}
IJ = {mul(x, y) for x in I for y in J}
assert IJ == {0, 8} and 2 not in IJ
assert scalar(2) == 0
checks += 2
print(json.dumps({
    "checks": checks,
    "ring_elements": 16,
    "algebra_elements": 2,
    "kernel": sorted(I),
    "kernel_product_values": sorted(I_products),
    "nonzero_kernel_product": {"e": 2, "f": 4, "ef": 8},
    "tensor_witness": {"J": sorted(J), "IJ": sorted(IJ),
                       "nonzero_quotient_class": 2, "image_in_A": 0},
    "control_rejected": r"The claim \(I^2=0\) is refuted by \(e\cdot f=ef\ne0\).",
}, indent=2))
