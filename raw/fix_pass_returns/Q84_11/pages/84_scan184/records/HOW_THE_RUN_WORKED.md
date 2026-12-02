# How the run worked: Q84_11_84_184

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_11_84_184

Page: cote 84, scan 184. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 11 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:22:29 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=23
2026-12-02 11:24:05 UTC  CROP  P01 P01_c01.jpg scan_box=223,67,475,162 size=700x264
2026-12-02 11:24:05 UTC  CROP  P02 P02_c01.jpg scan_box=637,186,724,310 size=491x700
2026-12-02 11:24:06 UTC  CROP  P02 P02_c02.jpg scan_box=849,226,1072,332 size=700x333
2026-12-02 11:24:06 UTC  CROP  P03 P03_c01.jpg scan_box=793,397,877,474 size=700x642
2026-12-02 11:24:06 UTC  CROP  P04 P04_c01.jpg scan_box=1133,276,1339,412 size=700x462
2026-12-02 11:24:06 UTC  CROP  P04 P04_c02.jpg scan_box=1117,440,1267,533 size=700x434
2026-12-02 11:24:06 UTC  CROP  P05 P05_c01.jpg scan_box=854,658,1405,799 size=700x179
2026-12-02 11:24:06 UTC  CROP  P06 P06_c01.jpg scan_box=480,961,539,1044 size=498x700
2026-12-02 11:24:07 UTC  CROP  P07 P07_c01.jpg scan_box=656,935,1003,1026 size=700x184
2026-12-02 11:24:07 UTC  CROP  P08 P08_c01.jpg scan_box=539,1159,742,1253 size=700x324
2026-12-02 11:24:07 UTC  CROP  P08 P08_c02.jpg scan_box=619,1290,698,1384 size=588x700
2026-12-02 11:24:07 UTC  CROP  P09 P09_c01.jpg scan_box=235,1427,665,1656 size=700x373
2026-12-02 11:24:07 UTC  CROP  P09 P09_c02.jpg scan_box=724,1367,1320,1603 size=700x277
2026-12-02 11:24:08 UTC  CROP  P10 P10_c01.jpg scan_box=809,1634,1223,1763 size=700x218
2026-12-02 11:24:08 UTC  CROP  P12 P12_c01.jpg scan_box=432,2012,532,2115 size=680x700
2026-12-02 11:24:08 UTC  CROP  P13 P13_c01.jpg scan_box=388,2088,595,2185 size=700x328
2026-12-02 11:24:08 UTC  CROP  P14 P14_c01.jpg scan_box=561,2155,630,2235 size=604x700
2026-12-02 11:24:08 UTC  CROP  P16 P16_c01.jpg scan_box=838,2143,907,2208 size=700x659
2026-12-02 11:24:09 UTC  CROP  P18 P18_c01.jpg scan_box=1039,2115,1614,2210 size=700x116
2026-12-02 11:24:09 UTC  CROP  P19 P19_c01.jpg scan_box=729,2197,1022,2292 size=700x227
2026-12-02 11:24:09 UTC  CROP  P20 P20_c01.jpg scan_box=537,2246,628,2335 size=700x685
2026-12-02 11:24:09 UTC  CROP  P22 P22_c01.jpg scan_box=1109,2217,1653,2316 size=700x127
2026-12-02 11:24:09 UTC  CROP  P23 P23_c01.jpg scan_box=775,2287,1083,2351 size=700x145
2026-12-02 11:24:09 UTC  CROP  P24 P24_c01.jpg scan_box=881,1898,1282,2093 size=700x340 on=G04
2026-12-02 11:24:10 UTC  CROP  P24 P24_c02.jpg scan_box=1282,1854,1669,2046 size=700x347 on=G04
2026-12-02 11:25:48 UTC  READINGS  places=20 letters=37 seen_sha256=079de98b8e5da1248e2ca32a1633cd00baade9ac6c2ccfdfc824c5a3de1dc662
2026-12-02 11:27:34 UTC  CROP  P10 P10_c02.jpg scan_box=1038,1635,1229,1755 size=700x440
2026-12-02 11:30:27 UTC  APPLY  places=20 changed=18 page_sha256=da1942e9ad219efcccad3ae633a975aeb1d22212e3a26cbc4fd039e1a6e123cb answers_sha256=336d33407db2e42f9594c756ec7101ae9c4d7c146dd9905533e27334fd75e9cb unknown_commands=0
2026-12-02 11:30:28 UTC  DONE  all conditions hold
2026-12-02 11:36:14 UTC  APPLY  places=20 changed=18 page_sha256=8613860a2989baf9e7944d693ffad09cad1d78d44db0af8c7dcb2f5167081bd0 answers_sha256=3c6a034ba32c2407650226f602b452ffce5b95c20ffe2923f54cea12eb805ca0 unknown_commands=0
2026-12-02 11:36:15 UTC  DONE  all conditions hold
2026-12-02 12:10:44 UTC  DONE  all conditions hold
```
