# How the run worked: Q118_04_118_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_04_118_039

Page: cote 118, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 20:10:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:37:29 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=18
2026-12-02 19:38:40 UTC  CROP  P01 P01_c01.jpg scan_box=212,210,381,311 size=700x418
2026-12-02 19:38:40 UTC  CROP  P05 P05_c01.jpg scan_box=826,487,905,616 size=429x700
2026-12-02 19:38:40 UTC  CROP  P09 P09_c01.jpg scan_box=1294,662,1683,818 size=700x281
2026-12-02 19:38:41 UTC  CROP  P11 P11_c01.jpg scan_box=1479,1157,1734,1261 size=700x285
2026-12-02 19:38:41 UTC  CROP  P12 P12_c01.jpg scan_box=533,1661,1058,1878 size=700x289
2026-12-02 19:38:42 UTC  CROP  P13 P13_c01.jpg scan_box=1331,1782,1741,1916 size=700x229 on=M01
2026-12-02 19:38:42 UTC  CROP  P14 P14_c01.jpg scan_box=775,1969,965,2081 size=700x413
2026-12-02 19:38:43 UTC  CROP  P15 P15_c01.jpg scan_box=1166,2161,1738,2286 size=700x153 on=G04
2026-12-02 19:38:43 UTC  CROP  P17 P17_c01.jpg scan_box=241,2348,357,2450 size=700x616
2026-12-02 19:38:43 UTC  CROP  P18 P18_c01.jpg scan_box=505,2403,979,2491 size=700x130
2026-12-02 19:38:44 UTC  CROP  P19 P19_c01.jpg scan_box=0,321,326,911 size=387x700 on=page.jpg
2026-12-02 19:38:44 UTC  CROP  P19 P19_c02.jpg scan_box=0,762,292,1182 size=487x700 on=page.jpg
2026-12-02 19:38:45 UTC  CROP  P20 P20_c01.jpg scan_box=1140,1635,1482,1827 size=700x393
2026-12-02 19:38:45 UTC  CROP  P20 P20_c02.jpg scan_box=1389,1611,1742,1766 size=700x307
2026-12-02 19:40:26 UTC  READINGS  places=12 letters=21 seen_sha256=0917035355499f46c757a4c17af174a2d375c3847b02e775abbeb2d30c90bf55
2026-12-02 19:41:08 UTC  CROP  P12 P12_c02.jpg scan_box=644,1784,1059,1886 size=700x172
2026-12-02 19:42:41 UTC  CROP  P19 P19_c03.jpg scan_box=0,457,263,932 size=388x700 on=page.jpg
2026-12-02 19:44:40 UTC  APPLY  places=12 changed=9 page_sha256=7bf4449fdd32984751edc0864dbb2069e2ee01f55c033a3f7dafa25e0b7b6682 answers_sha256=a7e2733e2ac22efad2e081c6f77efbf9e16e5b5eda0801019b93be40bd8075d4 unknown_commands=0
2026-12-02 19:44:40 UTC  DONE  all conditions hold
2026-12-02 20:08:04 UTC  CROP  X01 X01_c01.jpg scan_box=242,2304,694,2436 size=700x204 on=G05
2026-12-02 20:08:46 UTC  APPLY  places=12 changed=11 page_sha256=c2e9125fe1a7ae79780dbeeaaaa6dd6a0f80cb6b05a26d9d69d2f67adce11c20 answers_sha256=bfc677dcdd45fbd47b4a5d7f7d60ce33b28ec099967029c9645605100d8dade5 unknown_commands=0
2026-12-02 20:08:46 UTC  DONE  all conditions hold
2026-12-02 20:10:29 UTC  DONE  all conditions hold
```
