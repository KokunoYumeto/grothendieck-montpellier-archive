# How the run worked: Q57_29_57_169

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_29_57_169

Page: cote 57, scan 169. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:29 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=20
2026-12-03 15:20:50 UTC  CROP  P01 P01_c01.jpg scan_box=487,152,1065,251 size=700x120
2026-12-03 15:20:51 UTC  CROP  P02 P02_c01.jpg scan_box=1025,322,1304,408 size=700x216
2026-12-03 15:20:51 UTC  CROP  P04 P04_c01.jpg scan_box=648,412,777,469 size=700x309
2026-12-03 15:20:51 UTC  CROP  P06 P06_c01.jpg scan_box=704,521,846,602 size=700x399
2026-12-03 15:20:51 UTC  CROP  P07 P07_c01.jpg scan_box=1085,589,1390,700 size=700x255
2026-12-03 15:20:52 UTC  CROP  P08 P08_c01.jpg scan_box=353,733,626,805 size=700x185
2026-12-03 15:20:52 UTC  CROP  P09 P09_c01.jpg scan_box=1334,713,1648,782 size=700x154
2026-12-03 15:20:52 UTC  CROP  P09 P09_c02.jpg scan_box=357,798,551,880 size=700x296
2026-12-03 15:20:53 UTC  CROP  P10 P10_c01.jpg scan_box=845,908,988,1048 size=700x685
2026-12-03 15:20:53 UTC  CROP  P10 P10_c02.jpg scan_box=964,901,1229,997 size=700x254
2026-12-03 15:20:53 UTC  CROP  P11 P11_c01.jpg scan_box=601,1208,868,1277 size=700x181
2026-12-03 15:20:53 UTC  CROP  P12 P12_c01.jpg scan_box=1211,1189,1650,1265 size=700x121
2026-12-03 15:20:54 UTC  CROP  P13 P13_c01.jpg scan_box=675,1286,864,1350 size=700x237
2026-12-03 15:20:54 UTC  CROP  P14 P14_c01.jpg scan_box=427,1457,679,1529 size=700x200
2026-12-03 15:20:54 UTC  CROP  P15 P15_c01.jpg scan_box=1249,1442,1522,1517 size=700x192
2026-12-03 15:20:54 UTC  CROP  P16 P16_c01.jpg scan_box=1357,1518,1632,1605 size=700x221
2026-12-03 15:20:55 UTC  CROP  P17 P17_c01.jpg scan_box=432,1671,982,1770 size=700x126
2026-12-03 15:20:55 UTC  CROP  P18 P18_c01.jpg scan_box=1183,1756,1505,1835 size=700x172 on=G06
2026-12-03 15:20:56 UTC  CROP  P19 P19_c01.jpg scan_box=376,1831,544,1956 size=700x521
2026-12-03 15:20:56 UTC  CROP  P19 P19_c02.jpg scan_box=579,1823,1107,1929 size=700x141
2026-12-03 15:20:56 UTC  CROP  P21 P21_c01.jpg scan_box=1211,3,1659,160 size=700x245 on=page.jpg
2026-12-03 15:20:56 UTC  CROP  X01 X01_c01.jpg scan_box=475,1985,700,2066 size=700x252 on=G06
2026-12-03 15:22:26 UTC  READINGS  places=18 letters=35 seen_sha256=6575fdaee6537ab76ab137e0ac299bfdf5b412c97d5a2b798261240f27bc7fa3
2026-12-03 15:24:42 UTC  CROP  X02 X02_c01.jpg scan_box=934,792,1346,896 size=700x177 on=G03
2026-12-03 15:27:44 UTC  APPLY  places=18 changed=6 page_sha256=f6ad8e0f92b37161718bcfc0a9dc50aae3fd66fa877f5f9e21086f563e13b8b4 answers_sha256=58042cd1a4336937ec9861b5fbd413672a6ddda51296f096bc31fd0ae3dd0e5f unknown_commands=0
2026-12-03 15:27:44 UTC  DONE  all conditions hold
2026-12-03 15:28:21 UTC  DONE  all conditions hold
```
