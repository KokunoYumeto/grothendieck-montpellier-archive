# How the run worked: Q156x9_02_156-9_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_02_156-9_011

Page: cote 156-9, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 10:24:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 10:08:21 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=20
2026-12-03 10:09:54 UTC  CROP  P01 P01_c01.jpg scan_box=480,84,849,189 size=700x199
2026-12-03 10:09:54 UTC  CROP  P02 P02_c01.jpg scan_box=298,159,729,239 size=700x130
2026-12-03 10:09:54 UTC  CROP  P03 P03_c01.jpg scan_box=1258,202,1669,302 size=700x170
2026-12-03 10:09:54 UTC  CROP  P04 P04_c01.jpg scan_box=879,490,1093,558 size=700x222
2026-12-03 10:09:54 UTC  CROP  P04 P04_c02.jpg scan_box=789,551,1104,620 size=700x153
2026-12-03 10:09:54 UTC  CROP  P05 P05_c01.jpg scan_box=729,611,1012,682 size=700x176
2026-12-03 10:09:54 UTC  CROP  P06 P06_c01.jpg scan_box=294,1059,478,1161 size=700x388
2026-12-03 10:09:55 UTC  CROP  P08 P08_c01.jpg scan_box=259,1225,385,1293 size=700x378
2026-12-03 10:09:55 UTC  CROP  P10 P10_c01.jpg scan_box=823,1265,982,1378 size=700x497
2026-12-03 10:09:55 UTC  CROP  P11 P11_c01.jpg scan_box=690,1433,769,1543 size=503x700
2026-12-03 10:09:55 UTC  CROP  P12 P12_c01.jpg scan_box=977,1416,1248,1520 size=700x269
2026-12-03 10:09:55 UTC  CROP  P13 P13_c01.jpg scan_box=483,1565,1215,1696 size=700x125
2026-12-03 10:11:16 UTC  CROP  P13 P13_c02.jpg scan_box=558,1591,641,1683 size=632x700
2026-12-03 10:11:16 UTC  CROP  P14 P14_c01.jpg scan_box=1049,1709,1229,1801 size=700x358
2026-12-03 10:11:16 UTC  CROP  P15 P15_c01.jpg scan_box=1353,1711,1502,1799 size=700x413
2026-12-03 10:11:16 UTC  CROP  P16 P16_c01.jpg scan_box=303,1820,471,1922 size=700x425
2026-12-03 10:11:17 UTC  CROP  P17 P17_c01.jpg scan_box=527,1908,959,2031 size=700x199
2026-12-03 10:11:17 UTC  CROP  P18 P18_c01.jpg scan_box=317,2050,505,2130 size=700x298
2026-12-03 10:11:17 UTC  CROP  P19 P19_c01.jpg scan_box=1192,2113,1454,2188 size=700x200
2026-12-03 10:11:17 UTC  CROP  P19 P19_c02.jpg scan_box=1215,2193,1638,2277 size=700x139 on=G06
2026-12-03 10:11:17 UTC  CROP  P20 P20_c01.jpg scan_box=290,2263,459,2342 size=700x327
2026-12-03 10:12:35 UTC  READINGS  places=18 letters=35 seen_sha256=c8c38502c3a24e56fb3aae62af7ec7c4bcf401eea7348c7c0681e59a23d78804
2026-12-03 10:17:06 UTC  APPLY  places=18 changed=15 page_sha256=c13a2dbe48698bb251f60004a68a313f87bd23fb6849525df216d55d301f6a33 answers_sha256=abc78bb01e08ea175e9e20e35b3e5b401f5fa81ceb4556c8252b15d6fbf72e64 unknown_commands=0
2026-12-03 10:17:06 UTC  DONE  all conditions hold
2026-12-03 10:24:09 UTC  DONE  all conditions hold
```
