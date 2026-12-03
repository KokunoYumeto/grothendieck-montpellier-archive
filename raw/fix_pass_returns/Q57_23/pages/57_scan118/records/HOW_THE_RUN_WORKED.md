# How the run worked: Q57_23_57_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_23_57_118

Page: cote 57, scan 118. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 14 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-03 14:05:08 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=23
2026-12-03 14:06:50 UTC  CROP  P01 P01_c01.jpg scan_box=228,78,807,178 size=700x121
2026-12-03 14:06:51 UTC  CROP  P02 P02_c01.jpg scan_box=259,188,477,280 size=700x295
2026-12-03 14:06:51 UTC  CROP  P03 P03_c01.jpg scan_box=493,213,628,262 size=700x254
2026-12-03 14:06:51 UTC  CROP  P04 P04_c01.jpg scan_box=798,196,907,281 size=700x546
2026-12-03 14:06:51 UTC  CROP  P05 P05_c01.jpg scan_box=915,202,1082,261 size=700x247
2026-12-03 14:06:51 UTC  CROP  P06 P06_c01.jpg scan_box=1091,213,1184,286 size=700x549
2026-12-03 14:06:51 UTC  CROP  P07 P07_c01.jpg scan_box=693,516,787,615 size=665x700
2026-12-03 14:06:52 UTC  CROP  P10 P10_c01.jpg scan_box=1380,751,1671,851 size=700x241 on=page.jpg
2026-12-03 14:06:52 UTC  CROP  P11 P11_c01.jpg scan_box=863,871,1158,994 size=700x292
2026-12-03 14:06:52 UTC  CROP  P12 P12_c01.jpg scan_box=640,978,831,1025 size=700x172
2026-12-03 14:06:52 UTC  CROP  P13 P13_c01.jpg scan_box=333,1004,835,1061 size=700x79
2026-12-03 14:06:52 UTC  CROP  P14 P14_c01.jpg scan_box=932,986,1336,1120 size=700x232
2026-12-03 14:06:53 UTC  CROP  P14 P14_c02.jpg scan_box=636,1287,1006,1512 size=700x426
2026-12-03 14:06:53 UTC  CROP  P14 P14_c03.jpg scan_box=1056,1684,1177,1790 size=700x613
2026-12-03 14:06:53 UTC  CROP  P15 P15_c01.jpg scan_box=991,1812,1321,1900 size=700x187
2026-12-03 14:06:53 UTC  CROP  P16 P16_c01.jpg scan_box=1502,1820,1650,1888 size=700x322
2026-12-03 14:06:53 UTC  CROP  P18 P18_c01.jpg scan_box=955,1918,1066,1983 size=700x410
2026-12-03 14:06:53 UTC  CROP  P20 P20_c01.jpg scan_box=1337,1901,1637,1971 size=700x163
2026-12-03 14:06:54 UTC  CROP  P23 P23_c01.jpg scan_box=431,2084,1027,2135 size=700x60
2026-12-03 14:08:10 UTC  READINGS  places=17 letters=34 seen_sha256=96a19f642a9b70b85b8f43283acf4c5248d23d11083c410e486afd2eaa3fc570
2026-12-03 14:11:04 UTC  APPLY  places=17 changed=3 page_sha256=464e367a2f8d311718a743f3b302eaa70d97c9fe938e52c9511ef47a7fe328c5 answers_sha256=df383458a38e981883cea7d0fe644d0de7e3c7b649c67a1d023055b6e91b33c0 unknown_commands=0
2026-12-03 14:11:04 UTC  DONE  all conditions hold
2026-12-03 14:24:18 UTC  APPLY  places=17 changed=4 page_sha256=0ffeb9468e0a28db75c3ddffb70da274ae6154e79e8e8f8b590ec99f100f3933 answers_sha256=df383458a38e981883cea7d0fe644d0de7e3c7b649c67a1d023055b6e91b33c0 unknown_commands=0
2026-12-03 14:24:18 UTC  DONE  all conditions hold
```
