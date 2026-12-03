# How the run worked: Q157x5_68_157-5_341

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_68_157-5_341

Page: cote 157-5, scan 341. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:44 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=26
2026-12-03 15:34:58 UTC  CROP  P05 P05_c01.jpg scan_box=591,453,650,551 size=421x700
2026-12-03 15:34:59 UTC  CROP  P07 P07_c01.jpg scan_box=1354,389,1642,498 size=700x265
2026-12-03 15:34:59 UTC  CROP  P08 P08_c01.jpg scan_box=719,655,1203,784 size=700x187
2026-12-03 15:34:59 UTC  CROP  P09 P09_c01.jpg scan_box=695,834,983,941 size=700x260
2026-12-03 15:35:00 UTC  CROP  P12 P12_c01.jpg scan_box=421,1052,820,1159 size=700x188
2026-12-03 15:35:00 UTC  CROP  P15 P15_c01.jpg scan_box=645,1291,1188,1453 size=700x209
2026-12-03 15:35:01 UTC  CROP  P15 P15_c02.jpg scan_box=1117,1250,1645,1394 size=700x191
2026-12-03 15:35:01 UTC  CROP  P16 P16_c01.jpg scan_box=753,1374,1169,1525 size=700x254
2026-12-03 15:35:01 UTC  CROP  P17 P17_c01.jpg scan_box=510,1484,1058,1630 size=700x186
2026-12-03 15:35:02 UTC  CROP  P17 P17_c02.jpg scan_box=307,1549,968,1771 size=700x235
2026-12-03 15:35:02 UTC  CROP  P18 P18_c01.jpg scan_box=630,1757,855,1865 size=700x336
2026-12-03 15:35:03 UTC  CROP  P19 P19_c01.jpg scan_box=1188,1782,1389,1875 size=700x324
2026-12-03 15:35:03 UTC  CROP  P20 P20_c01.jpg scan_box=1379,1755,1658,1847 size=700x231
2026-12-03 15:35:03 UTC  CROP  P22 P22_c01.jpg scan_box=1162,1876,1381,1990 size=700x364
2026-12-03 15:35:04 UTC  CROP  P23 P23_c01.jpg scan_box=321,2090,434,2164 size=700x458
2026-12-03 15:35:04 UTC  CROP  P24 P24_c01.jpg scan_box=769,2173,994,2260 size=700x271
2026-12-03 15:36:54 UTC  READINGS  places=14 letters=14 seen_sha256=ff0d58a22975f5d937d5c221fd24c7cb5c3e10c739cb50b29b33c571390d9db2
2026-12-03 15:38:27 UTC  CROP  P12 P12_c02.jpg scan_box=467,1132,692,1228 size=700x299
2026-12-03 15:39:53 UTC  APPLY  places=14 changed=12 page_sha256=d524a36963ee4af3360846b0ee4e4c153351a47d755c5a458f52ddcec17a3053 answers_sha256=a774b1eac95a859c6a621ffa8db153e16b78aa3fe5ca9d2ae548d7a633e867f0 unknown_commands=0
2026-12-03 15:39:53 UTC  DONE  all conditions hold
2026-12-03 15:57:52 UTC  DONE  all conditions hold
```
