"""Independent finite audit of the frame example in unit 012.

Checks every coordinate pair Z -> X,Y, not only the selected pair in the
writer's certificate. Bitsets give an independently encoded finite model.
No assertion about the general geometric-topos theorem is mechanized here.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json

checked = 0
outputs = set()
for sx in product(range(2), repeat=4):
    for ty in product(range(3), repeat=4):
        pair = tuple(3 * sx[z] + ty[z] for z in range(4))
        images = []
        for w in range(64):
            by_rectangles = 0
            for u in range(4):
                for v in range(8):
                    rectangle = sum(1 << (3 * x + y)
                                    for x in range(2) for y in range(3)
                                    if (u >> x) & 1 and (v >> y) & 1)
                    if rectangle & ~w == 0:
                        by_rectangles |= sum(1 << z for z in range(4)
                                             if (u >> sx[z]) & 1
                                             and (v >> ty[z]) & 1)
            inverse_image = sum(1 << z for z in range(4) if (w >> pair[z]) & 1)
            assert by_rectangles == inverse_image
            images.append(inverse_image)
            checked += 1
        outputs.add(tuple(images))
        if sx == (0, 0, 1, 1) and ty == (0, 1, 1, 2):
            chosen = images

assert len(outputs) == 6 ** 4 == 1296
assert checked == 1296 * 64 == 82944
assert chosen[(1 << 0) | (1 << 4)] == 0b0101
counts = Counter(chosen)
assert set(counts) == set(range(16)) and set(counts.values()) == {4}

# The two coordinate restrictions recover sx and ty, so no two coordinate
# pairs gave the same universal extension in the independent enumeration.
for h in outputs:
    x_values = [h[sum(1 << (3 * x + y) for y in range(3))] for x in range(2)]
    y_values = [h[sum(1 << (3 * x + y) for x in range(2))] for y in range(3)]
    assert x_values[0] | x_values[1] == 15
    assert x_values[0] & x_values[1] == 0
    assert y_values[0] | y_values[1] | y_values[2] == 15
    assert all(y_values[i] & y_values[j] == 0
               for i in range(3) for j in range(i))

report = {'status': 'PASS', 'coordinate_pairs': 1296,
          'subset_extension_checks': checked,
          'distinct_universal_maps': len(outputs),
          'selected_fibre_distribution': dict(sorted(counts.items())),
          'scope': 'Independent bitset verification of every pair of finite coordinate maps; general proof and topos claims audited mathematically.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report))
