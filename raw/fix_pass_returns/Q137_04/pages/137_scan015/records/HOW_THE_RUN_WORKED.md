# How the run worked: Q137_04_137_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_04_137_015

Page: cote 137, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 14:40:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:21:26 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=27
2026-12-03 14:22:17 UTC  CROP  P02 P02_c01.jpg scan_box=728,139,879,207 size=700x315
2026-12-03 14:22:17 UTC  CROP  P03 P03_c01.jpg scan_box=894,140,990,202 size=700x452
2026-12-03 14:22:18 UTC  CROP  P04 P04_c01.jpg scan_box=682,184,1260,243 size=700x71
2026-12-03 14:22:18 UTC  CROP  P05 P05_c01.jpg scan_box=604,280,686,340 size=700x512
2026-12-03 14:22:19 UTC  CROP  P06 P06_c01.jpg scan_box=1022,269,1220,341 size=700x255
2026-12-03 14:22:19 UTC  CROP  P08 P08_c01.jpg scan_box=275,545,407,607 size=700x329
2026-12-03 14:22:19 UTC  CROP  P10 P10_c01.jpg scan_box=992,626,1183,697 size=700x260
2026-12-03 14:22:20 UTC  CROP  P11 P11_c01.jpg scan_box=455,704,736,779 size=700x187
2026-12-03 14:22:20 UTC  CROP  P12 P12_c01.jpg scan_box=1118,708,1387,771 size=700x164
2026-12-03 14:22:21 UTC  CROP  P13 P13_c01.jpg scan_box=560,786,1087,856 size=700x93 on=G02
2026-12-03 14:22:21 UTC  CROP  P14 P14_c01.jpg scan_box=1204,1116,1415,1204 size=700x292 on=G03
2026-12-03 14:22:22 UTC  CROP  P15 P15_c01.jpg scan_box=817,1220,948,1278 size=700x310
2026-12-03 14:22:22 UTC  CROP  P16 P16_c01.jpg scan_box=928,1457,1182,1522 size=700x179 on=G04
2026-12-03 14:22:22 UTC  CROP  P17 P17_c01.jpg scan_box=310,1543,407,1608 size=700x469
2026-12-03 14:22:23 UTC  CROP  P19 P19_c01.jpg scan_box=579,1621,757,1707 size=700x338
2026-12-03 14:22:23 UTC  CROP  P20 P20_c01.jpg scan_box=337,1715,473,1779 size=700x329 on=G05
2026-12-03 14:22:24 UTC  CROP  P22 P22_c01.jpg scan_box=1093,1696,1218,1781 size=700x476 on=G05
2026-12-03 14:22:24 UTC  CROP  P23 P23_c01.jpg scan_box=1208,1702,1426,1783 size=700x260 on=G05
2026-12-03 14:22:24 UTC  CROP  P24 P24_c01.jpg scan_box=1159,1903,1392,1987 size=700x252
2026-12-03 14:22:25 UTC  CROP  P25 P25_c01.jpg scan_box=629,1987,723,2043 size=700x417
2026-12-03 14:22:25 UTC  CROP  P26 P26_c01.jpg scan_box=761,1962,1295,2067 size=700x138
2026-12-03 14:22:26 UTC  CROP  P27 P27_c01.jpg scan_box=244,2123,891,2193 size=700x76
2026-12-03 14:22:26 UTC  CROP  P28 P28_c01.jpg scan_box=29,1628,439,1927 size=700x510 on=page.jpg
2026-12-03 14:22:26 UTC  CROP  P29 P29_c01.jpg scan_box=25,1864,425,2211 size=700x607 on=page.jpg
2026-12-03 14:23:37 UTC  CROP  P04 P04_c02.jpg scan_box=1099,184,1243,219 size=700x170
2026-12-03 14:23:37 UTC  CROP  P10 P10_c02.jpg scan_box=1134,626,1208,692 size=700x624
2026-12-03 14:24:12 UTC  READINGS  places=24 letters=45 seen_sha256=6b178acaf6985ca3f53a99ad38a5cf64b6324c9cc1c4f214040de531c2cd3853
2026-12-03 14:28:31 UTC  APPLY  places=24 changed=16 page_sha256=a1e473c3a4255f196261db930411ec54f1286ce28c7016307c4381a1e98e2f45 answers_sha256=bbd832d259e040f83fb4f2f62efd6bb33b8d5bbe9da973b2342791cc1358b2fe unknown_commands=0
2026-12-03 14:28:31 UTC  DONE  all conditions hold
2026-12-03 14:39:23 UTC  APPLY  places=24 changed=16 page_sha256=9cd6ba6a184062da1e772aa6375d1c3ee794f9df476733c530e276fa962e8407 answers_sha256=bbd832d259e040f83fb4f2f62efd6bb33b8d5bbe9da973b2342791cc1358b2fe unknown_commands=0
2026-12-03 14:39:23 UTC  DONE  all conditions hold
2026-12-03 14:40:08 UTC  DONE  all conditions hold
```
