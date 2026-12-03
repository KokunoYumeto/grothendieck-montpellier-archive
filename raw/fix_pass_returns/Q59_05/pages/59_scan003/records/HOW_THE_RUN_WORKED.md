# How the run worked: Q59_05_59_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_05_59_003

Page: cote 59, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 15:05:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 12 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:00:29 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=25
2026-12-03 15:01:24 UTC  CROP  P04 P04_c01.jpg scan_box=850,318,997,421 size=700x490
2026-12-03 15:01:25 UTC  CROP  P05 P05_c01.jpg scan_box=722,526,875,616 size=700x412
2026-12-03 15:01:25 UTC  CROP  P06 P06_c01.jpg scan_box=1174,623,1241,710 size=539x700
2026-12-03 15:01:25 UTC  CROP  P07 P07_c01.jpg scan_box=896,736,955,812 size=543x700
2026-12-03 15:01:25 UTC  CROP  P08 P08_c01.jpg scan_box=859,1223,1042,1321 size=700x375
2026-12-03 15:01:26 UTC  CROP  P08 P08_c02.jpg scan_box=1240,1225,1554,1322 size=700x216
2026-12-03 15:01:26 UTC  CROP  P09 P09_c01.jpg scan_box=638,1441,757,1533 size=700x541
2026-12-03 15:01:26 UTC  CROP  P11 P11_c01.jpg scan_box=1357,1421,1595,1477 size=700x165
2026-12-03 15:01:26 UTC  CROP  P12 P12_c01.jpg scan_box=418,1545,570,1628 size=700x382 on=G04
2026-12-03 15:01:26 UTC  CROP  P15 P15_c01.jpg scan_box=250,1660,325,1734 size=700x691 on=G04
2026-12-03 15:01:27 UTC  CROP  P16 P16_c01.jpg scan_box=986,1625,1047,1695 size=610x700
2026-12-03 15:01:27 UTC  CROP  P17 P17_c01.jpg scan_box=1208,1630,1362,1732 size=700x464
2026-12-03 15:01:27 UTC  CROP  P18 P18_c01.jpg scan_box=544,1740,599,1807 size=575x700
2026-12-03 15:01:27 UTC  CROP  P19 P19_c01.jpg scan_box=722,1740,889,1798 size=700x243
2026-12-03 15:01:28 UTC  CROP  P20 P20_c01.jpg scan_box=1015,1730,1302,1807 size=700x188
2026-12-03 15:01:28 UTC  CROP  P21 P21_c01.jpg scan_box=1322,1726,1498,1794 size=700x270
2026-12-03 15:01:28 UTC  CROP  P22 P22_c01.jpg scan_box=1015,1814,1166,1908 size=700x436
2026-12-03 15:01:28 UTC  CROP  P24 P24_c01.jpg scan_box=625,1917,830,1974 size=700x195
2026-12-03 15:01:29 UTC  CROP  P25 P25_c01.jpg scan_box=429,1993,805,2094 size=700x188
2026-12-03 15:01:29 UTC  CROP  P25 P25_c02.jpg scan_box=923,1974,1279,2065 size=700x179
2026-12-03 15:03:14 UTC  READINGS  places=18 letters=35 seen_sha256=6e40cfba7caf68418acbbf222ff54e82aacd1fbb1f2a0767748e3dd29cc2dc8a
2026-12-03 15:05:44 UTC  APPLY  places=18 changed=13 page_sha256=c5c47a890a2909f28f075ff544c6123f76aa6bfeeb92977eb54bca6278bddf5c answers_sha256=a79691b073010a3a36f6ac50e0411d06ec7aa0a1c6515f170580d4d3f3f4b44e unknown_commands=0
2026-12-03 15:05:44 UTC  DONE  all conditions hold
```
