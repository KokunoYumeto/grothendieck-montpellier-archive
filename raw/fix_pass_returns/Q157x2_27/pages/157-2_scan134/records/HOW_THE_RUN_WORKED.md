# How the run worked: Q157x2_27_157-2_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_27_157-2_134

Page: cote 157-2, scan 134. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:54 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=19
2026-12-03 15:21:44 UTC  CROP  P01 P01_c01.jpg scan_box=220,31,355,170 size=680x700
2026-12-03 15:21:45 UTC  CROP  P05 P05_c01.jpg scan_box=231,418,471,537 size=700x347
2026-12-03 15:21:45 UTC  CROP  P05 P05_c02.jpg scan_box=1327,424,1620,568 size=700x344
2026-12-03 15:21:45 UTC  CROP  P05 P05_c03.jpg scan_box=694,686,1152,932 size=700x376
2026-12-03 15:21:45 UTC  CROP  P06 P06_c01.jpg scan_box=1164,1127,1219,1188 size=631x700
2026-12-03 15:21:46 UTC  CROP  P11 P11_c01.jpg scan_box=1208,1722,1382,1795 size=700x294
2026-12-03 15:21:46 UTC  CROP  P12 P12_c01.jpg scan_box=276,1854,392,1918 size=700x386
2026-12-03 15:21:46 UTC  CROP  P15 P15_c01.jpg scan_box=897,1960,1122,2030 size=700x218 on=G04
2026-12-03 15:21:47 UTC  CROP  P16 P16_c01.jpg scan_box=649,2073,1168,2148 size=700x101
2026-12-03 15:21:47 UTC  CROP  P17 P17_c01.jpg scan_box=289,2255,462,2330 size=700x303
2026-12-03 15:21:47 UTC  CROP  P18 P18_c01.jpg scan_box=1446,2206,1631,2292 size=700x325
2026-12-03 15:21:47 UTC  CROP  P19 P19_c01.jpg scan_box=916,2273,1103,2342 size=700x258
2026-12-03 15:23:14 UTC  READINGS  places=10 letters=10 seen_sha256=b741c18d00d82a273155cbb9f636ed5986368d7e8a64eeaaa251277b4409a4d5
2026-12-03 15:24:30 UTC  APPLY  places=10 changed=9 page_sha256=ca7cc40340d16ee09d5e3066406ce67d05de7daf2abfb83fa7b27483dcdb3fdf answers_sha256=22af0cf10f92d7ff35c3117c3717b1e592cfdf4c52bd11b440aacfad41137a4b unknown_commands=0
2026-12-03 15:24:30 UTC  DONE  all conditions hold
```
