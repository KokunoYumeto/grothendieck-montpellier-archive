# How the run worked: Q157x2_52_157-2_262

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_52_157-2_262

Page: cote 157-2, scan 262. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:00 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=22
2026-12-03 15:52:07 UTC  CROP  P01 P01_c01.jpg scan_box=451,326,740,424 size=700x237
2026-12-03 15:52:07 UTC  CROP  P03 P03_c01.jpg scan_box=211,558,470,653 size=700x257
2026-12-03 15:52:07 UTC  CROP  P04 P04_c01.jpg scan_box=615,562,778,632 size=700x301
2026-12-03 15:52:08 UTC  CROP  P08 P08_c01.jpg scan_box=765,695,1453,783 size=700x90
2026-12-03 15:52:08 UTC  CROP  P11 P11_c01.jpg scan_box=1396,996,1591,1074 size=700x280
2026-12-03 15:52:08 UTC  CROP  P13 P13_c01.jpg scan_box=539,1266,614,1331 size=700x607
2026-12-03 15:52:08 UTC  CROP  P14 P14_c01.jpg scan_box=387,1353,608,1437 size=700x266
2026-12-03 15:52:09 UTC  CROP  P15 P15_c01.jpg scan_box=1256,1302,1636,1457 size=700x286
2026-12-03 15:52:09 UTC  CROP  P15 P15_c02.jpg scan_box=209,1485,513,1555 size=700x161
2026-12-03 15:52:10 UTC  CROP  P19 P19_c01.jpg scan_box=351,1689,456,1755 size=700x440
2026-12-03 15:52:10 UTC  CROP  P20 P20_c01.jpg scan_box=1195,1688,1569,1809 size=700x226
2026-12-03 15:52:11 UTC  CROP  P21 P21_c01.jpg scan_box=1277,1844,1565,1934 size=700x219
2026-12-03 15:53:58 UTC  READINGS  places=11 letters=11 seen_sha256=9dcb829cb427b9c4b0bc69e7842717474d6861c919e3405292fbb41e7dc04181
2026-12-03 15:56:31 UTC  CROP  X01 X01_c01.jpg scan_box=1148,2017,1406,2099 size=700x222 on=G05
2026-12-03 15:56:32 UTC  CROP  P22 P22_c01.jpg scan_box=1147,2170,1409,2240 size=700x187 on=G05
2026-12-03 15:56:32 UTC  CROP  P12 P12_c01.jpg scan_box=601,1143,1049,1239 size=700x150 on=G03
2026-12-03 15:58:00 UTC  APPLY  places=11 changed=10 page_sha256=b4bb8f934d767326178ed09d369b0d8012bb9cbae4d671f590ef00beb82be6a0 answers_sha256=23af776990c96d584c00ce960eedfba2b4ffe6067a48803776cce96b52a481dd unknown_commands=0
2026-12-03 15:58:01 UTC  DONE  all conditions hold
2026-12-03 15:58:32 UTC  DONE  all conditions hold
```
