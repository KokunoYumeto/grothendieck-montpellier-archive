#!/usr/bin/env python3
"""Give each of the ten checked originals its exact mathematical reason."""
from c7_record_result import read, write

reasons = {
 'B-00791': 'The three-object star with at most fourteen arrows is the same category covered by the complete fifteen-arrow many-object theorem; both star orientations and all corner actions are retained.',
 'B-00792': 'Every category with at least three objects and at most fourteen arrows is covered directly by the checked fifteen-arrow many-object theorem, with the identity-inclusive count unchanged.',
 'B-00793': 'The three-object category with a nontrivial strongly connected component and at most fourteen arrows satisfies the checked fifteen-arrow theorem without any change of category or support.',
 'B-00973': 'The three-object inward or outward star through thirteen arrows lies in the exact scope of the proved fifteen-arrow many-object theorem, with both nonempty legs retained.',
 'B-00974': 'A category with at least four objects and exactly thirteen arrows lies in the proved fifteen-arrow many-object scope; the original exact-thirteen condition is retained explicitly.',
 'B-00977': 'The original three-object strongly connected-component assertion through thirteen arrows follows on the identical category from the complete fifteen-arrow many-object theorem.',
 'B-01008': 'The three-object star through twelve arrows, with arbitrary endomorphisms and compatible actions, is included unchanged in the proved fifteen-arrow many-object theorem.',
 'B-00978': 'The two-object triangular category through thirteen arrows is carried by an explicit object-renaming isomorphism into the checked fifteen-arrow triangular theorem; an empty crossing set gives two components.',
 'B-01012': 'The two-object triangular category through twelve arrows is covered by the exact fifteen-arrow triangular scope after the displayed strict object isomorphism, including the empty-crossing disconnected case.',
 'B-00944': 'The seventeen-arrow profile has projective initial augmentation. The projective-final case follows from the endpoint theorem; otherwise the actual eQC cover either kills squares or supplies a strict sectioned quotient removing two final loops, with all naturality equations proved.',
}
header, rows = read('INVENTORY.tsv')
for row in rows:
    if row['row_id'] in reasons:
        assert row['status'] == 'proved'
        row['reason'] = reasons[row['row_id']]
write('INVENTORY.tsv', header, rows)
