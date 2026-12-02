# How the run worked: Q80_07_80_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_07_80_044

Page: cote 80, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:20:10 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=19
2026-12-02 09:21:35 UTC  CROP  P01 P01_c01.jpg scan_box=246,64,574,143 size=700x169
2026-12-02 09:21:35 UTC  CROP  P02 P02_c01.jpg scan_box=408,136,800,246 size=700x196
2026-12-02 09:21:36 UTC  CROP  P02 P02_c02.jpg scan_box=830,137,1272,229 size=700x146
2026-12-02 09:21:36 UTC  CROP  P03 P03_c01.jpg scan_box=562,371,999,494 size=700x197
2026-12-02 09:21:36 UTC  CROP  P04 P04_c01.jpg scan_box=1100,488,1185,551 size=700x519
2026-12-02 09:21:37 UTC  CROP  P05 P05_c01.jpg scan_box=537,610,1123,711 size=700x121
2026-12-02 09:21:37 UTC  CROP  P08 P08_c01.jpg scan_box=941,821,1243,931 size=700x255
2026-12-02 09:21:38 UTC  CROP  P10 P10_c01.jpg scan_box=1443,910,1588,990 size=700x386
2026-12-02 09:21:38 UTC  CROP  P11 P11_c01.jpg scan_box=381,1066,565,1247 size=700x689
2026-12-02 09:21:39 UTC  CROP  P12 P12_c01.jpg scan_box=427,1226,602,1338 size=700x448
2026-12-02 09:21:39 UTC  CROP  P12 P12_c02.jpg scan_box=246,1335,645,1447 size=700x196
2026-12-02 09:21:40 UTC  CROP  P14 P14_c01.jpg scan_box=499,1591,924,1702 size=700x183
2026-12-02 09:21:40 UTC  CROP  P15 P15_c01.jpg scan_box=218,1743,440,1824 size=700x255
2026-12-02 09:21:41 UTC  CROP  P16 P16_c01.jpg scan_box=454,1798,884,1945 size=700x239
2026-12-02 09:21:41 UTC  CROP  P16 P16_c02.jpg scan_box=1247,1885,1447,1981 size=700x336
2026-12-02 09:21:41 UTC  CROP  P17 P17_c01.jpg scan_box=772,2116,1058,2202 size=700x210
2026-12-02 09:21:42 UTC  CROP  P20 P20_c01.jpg scan_box=1369,1168,1669,1630 size=455x700 on=page.jpg
2026-12-02 09:21:42 UTC  CROP  P20 P20_c02.jpg scan_box=1381,1542,1669,2017 size=424x700 on=page.jpg
2026-12-02 09:21:42 UTC  CROP  P21 P21_c01.jpg scan_box=11,1140,379,1543 size=639x700 on=page.jpg
2026-12-02 09:22:49 UTC  CROP  P07 P07_c01.jpg scan_box=1469,720,1661,840 size=700x438
2026-12-02 09:23:34 UTC  READINGS  places=16 letters=32 seen_sha256=22a7cda9e9c5aa2574893c94d510a211d37763551e82cbb4b7fac7a6a5008a4d
2026-12-02 09:26:26 UTC  APPLY  places=16 changed=6 page_sha256=6c66959dcf2381b868514df29963530bb59f5293db199aac3ca4ac21944ef4a7 answers_sha256=f8a22e2a8c383e6895668c819741b4d0b7a72d6dcbc45910d5641ef7687b800d unknown_commands=0
2026-12-02 09:26:26 UTC  DONE  all conditions hold
2026-12-02 09:47:29 UTC  DONE  all conditions hold
```
