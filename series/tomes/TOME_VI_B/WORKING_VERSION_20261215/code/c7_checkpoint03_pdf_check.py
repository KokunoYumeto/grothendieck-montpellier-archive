#!/usr/bin/env python3
"""Measure every PDF line and render checkpoint03's new-proof samples."""
import c7_pdf_check

c7_pdf_check.TARGETS = [
    'cor:finmon-fifteen-two-objects',
    'thm:finmon-cp2-lower16',
    'thm:finmon-right-zero-small-last-stalk',
    'cor:finmon-weaker-global-bounds',
    'prop:finmon-biset-core-prune',
    'cor:finmon-small-triangular-consequences',
    'prop:finmon-thirteen-seven-contractible',
    'prop:finmon-twelve-three-condensation',
    'thm:finmon-cp2-upper40',
    'thm:finmon-cp2-lower13',
]

if __name__ == '__main__':
    c7_pdf_check.main()
