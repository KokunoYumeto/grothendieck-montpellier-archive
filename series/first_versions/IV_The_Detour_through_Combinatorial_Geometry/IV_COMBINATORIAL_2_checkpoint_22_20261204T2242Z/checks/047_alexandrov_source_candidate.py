"""A bounded arithmetic check of Alexandrov 2303.09533v1, PDF p. 7."""
import json
from fractions import Fraction
from pathlib import Path
from math import ceil

printed = Fraction(46*4,12)
preceding_six = Fraction(46*6,12)
assert ceil(printed) == 16
assert ceil(preceding_six) == 23
out = {
    'status':'PASS',
    'printed_expression':'ceil(46*4/12)',
    'printed_expression_exact':str(printed),
    'actual_ceiling':16,
    'source_displayed_value':23,
    'preceding_established_cusp_bound':6,
    'correct_substitution':'ceil(46*6/12)',
    'correct_value':23,
    'scope':'Literal multiplier in the p. 7 display only. The stated lower bound 23 follows from the immediately preceding bound 6 and is not refuted.'
}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
