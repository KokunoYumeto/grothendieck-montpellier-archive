#!/usr/bin/env python3
"""Run the full PDF measurements with checkpoint02's new-proof samples."""
import c7_pdf_check

c7_pdf_check.TARGETS = [
    'thm:finmon-fifteen-many-objects',
    'lem:finmon-three-four-five-rank-three',
    'thm:finmon-projective-endpoints-seventeen',
    'thm:finmon-projective-endpoints-sixteen',
    'cor:finmon-smaller-many-object-bounds',
    'cor:finmon-smaller-triangular-bounds',
    'prop:finmon-small-last-stalk-seventeen',
]

if __name__ == '__main__':
    c7_pdf_check.main()
