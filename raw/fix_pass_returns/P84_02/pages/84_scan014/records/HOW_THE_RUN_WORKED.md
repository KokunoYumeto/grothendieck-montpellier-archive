# How the run worked: P84_02_84_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_02_84_014

Page: cote 84, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 08:29:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:42 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=13
2026-12-02 08:20:59 UTC  CROP  P01 P01_c01.jpg scan_box=1068,17,1315,128 size=700x315
2026-12-02 08:20:59 UTC  CROP  P02 P02_c01.jpg scan_box=273,154,671,252 size=700x172
2026-12-02 08:20:59 UTC  CROP  P03 P03_c01.jpg scan_box=550,270,815,345 size=700x198
2026-12-02 08:20:59 UTC  CROP  P03 P03_c02.jpg scan_box=925,269,1338,353 size=700x142
2026-12-02 08:20:59 UTC  CROP  P05 P05_c01.jpg scan_box=835,499,1184,740 size=700x483
2026-12-02 08:21:00 UTC  CROP  P05 P05_c02.jpg scan_box=1202,489,1608,582 size=700x160
2026-12-02 08:21:00 UTC  CROP  P07 P07_c01.jpg scan_box=791,1033,952,1121 size=700x383
2026-12-02 08:21:00 UTC  CROP  P08 P08_c01.jpg scan_box=625,1166,976,1243 size=700x154
2026-12-02 08:21:00 UTC  CROP  P09 P09_c01.jpg scan_box=969,1091,1627,1217 size=700x134
2026-12-02 08:21:00 UTC  CROP  P10 P10_c01.jpg scan_box=241,1297,778,1386 size=700x116
2026-12-02 08:21:00 UTC  CROP  P11 P11_c01.jpg scan_box=372,1349,774,1794 size=632x700
2026-12-02 08:21:01 UTC  CROP  P11 P11_c02.jpg scan_box=790,1656,1019,1936 size=572x700
2026-12-02 08:21:01 UTC  CROP  P11 P11_c03.jpg scan_box=1117,1241,1593,1400 size=700x234
2026-12-02 08:21:01 UTC  CROP  P12 P12_c01.jpg scan_box=500,1944,721,2037 size=700x295
2026-12-02 08:21:01 UTC  CROP  P13 P13_c01.jpg scan_box=558,2020,1007,2159 size=700x217
2026-12-02 08:21:01 UTC  CROP  P13 P13_c02.jpg scan_box=1015,2011,1331,2112 size=700x224
2026-12-02 08:21:01 UTC  CROP  P13 P13_c03.jpg scan_box=1411,1977,1678,2090 size=700x296
2026-12-02 08:22:16 UTC  CROP  P11 P11_c04.jpg scan_box=564,1712,681,1803 size=700x544
2026-12-02 08:23:01 UTC  READINGS  places=11 letters=22 seen_sha256=66389e577dcb64745179e7a094a9fff470c895d8ba0a930f38197ac7da33b344
2026-12-02 08:26:27 UTC  APPLY  places=11 changed=6 page_sha256=66e269e7d850715e28acb23dec8bd1849df21a23930245a5e49b29ebf669882e answers_sha256=630857c7f590960c184f115b838bd28d4defd5c5582763478debfb9a7dad2ecc unknown_commands=0
2026-12-02 08:26:27 UTC  DONE  all conditions hold
2026-12-02 08:29:05 UTC  DONE  all conditions hold
```
