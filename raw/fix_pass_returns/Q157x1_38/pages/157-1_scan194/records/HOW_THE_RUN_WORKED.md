# How the run worked: Q157x1_38_157-1_194

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_38_157-1_194

Page: cote 157-1, scan 194. Written by tools/done.py from out/progress.log, 2026-12-03 18:59:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:47:26 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-03 18:48:16 UTC  CROP  P01 P01_c01.jpg scan_box=545,145,781,233 size=700x261
2026-12-03 18:48:17 UTC  CROP  P01 P01_c02.jpg scan_box=1247,119,1385,206 size=700x441
2026-12-03 18:48:17 UTC  CROP  P04 P04_c01.jpg scan_box=1412,662,1615,777 size=700x397
2026-12-03 18:48:17 UTC  CROP  P04 P04_c02.jpg scan_box=190,788,512,901 size=700x246
2026-12-03 18:48:17 UTC  CROP  P05 P05_c01.jpg scan_box=850,779,1040,868 size=700x328
2026-12-03 18:48:17 UTC  CROP  P06 P06_c01.jpg scan_box=195,912,413,1008 size=700x308
2026-12-03 18:48:17 UTC  CROP  P09 P09_c01.jpg scan_box=310,1414,795,1520 size=700x153
2026-12-03 18:48:17 UTC  CROP  P10 P10_c01.jpg scan_box=516,1521,672,1703 size=600x700
2026-12-03 18:48:18 UTC  CROP  P13 P13_c01.jpg scan_box=1108,1862,1248,1945 size=700x415
2026-12-03 18:48:18 UTC  CROP  P14 P14_c01.jpg scan_box=224,2080,502,2201 size=700x305
2026-12-03 18:49:27 UTC  CROP  X01 X01_c01.jpg scan_box=1077,1634,1228,1757 size=700x570 on=G04
2026-12-03 18:49:50 UTC  READINGS  places=8 letters=8 seen_sha256=616aba2f77c64778c0c665cf1de0b85cfd201169defcfdbe4e2c44c91b350a42
2026-12-03 18:52:09 UTC  APPLY  places=8 changed=5 page_sha256=523da6bd3df3eac6bcd2e757200a4ed96f8e447e254de8b36c113a66af712608 answers_sha256=abccc145c34023a6edec71359b2825c3679107c119f61f8198027f0f9f76f203 unknown_commands=0
2026-12-03 18:52:09 UTC  DONE  all conditions hold
2026-12-03 18:59:36 UTC  DONE  all conditions hold
```
