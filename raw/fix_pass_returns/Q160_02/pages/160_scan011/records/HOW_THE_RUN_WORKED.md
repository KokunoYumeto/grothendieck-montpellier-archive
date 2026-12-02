# How the run worked: Q160_02_160_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_02_160_011

Page: cote 160, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 5 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:23:49 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=28
2026-12-02 09:25:08 UTC  CROP  P01 P01_c01.jpg scan_box=258,53,394,135 size=700x422
2026-12-02 09:25:08 UTC  CROP  P01 P01_c02.jpg scan_box=607,74,1037,231 size=700x256
2026-12-02 09:25:08 UTC  CROP  P02 P02_c01.jpg scan_box=671,341,963,461 size=700x288
2026-12-02 09:25:08 UTC  CROP  P03 P03_c01.jpg scan_box=309,512,569,638 size=700x339
2026-12-02 09:25:08 UTC  CROP  P07 P07_c01.jpg scan_box=1361,737,1581,827 size=700x286
2026-12-02 09:25:08 UTC  CROP  P09 P09_c01.jpg scan_box=1322,845,1460,936 size=700x462
2026-12-02 09:25:09 UTC  CROP  P11 P11_c01.jpg scan_box=1540,866,1653,964 size=700x607
2026-12-02 09:25:09 UTC  CROP  P13 P13_c01.jpg scan_box=1074,1114,1479,1200 size=700x149
2026-12-02 09:25:09 UTC  CROP  P13 P13_c02.jpg scan_box=784,1126,1012,1212 size=700x264
2026-12-02 09:25:09 UTC  CROP  P15 P15_c01.jpg scan_box=660,1377,989,1477 size=700x213
2026-12-02 09:25:09 UTC  CROP  P16 P16_c01.jpg scan_box=319,1520,434,1585 size=700x396
2026-12-02 09:25:10 UTC  CROP  P17 P17_c01.jpg scan_box=796,1511,1020,1593 size=700x256
2026-12-02 09:25:10 UTC  CROP  P19 P19_c01.jpg scan_box=367,1813,480,1904 size=700x564
2026-12-02 09:25:10 UTC  CROP  P20 P20_c01.jpg scan_box=1016,1803,1289,1888 size=700x218
2026-12-02 09:25:10 UTC  CROP  P21 P21_c01.jpg scan_box=1307,1883,1642,1977 size=700x196
2026-12-02 09:25:10 UTC  CROP  P23 P23_c01.jpg scan_box=912,2039,1006,2114 size=700x559
2026-12-02 09:25:10 UTC  CROP  P24 P24_c01.jpg scan_box=1288,2037,1592,2107 size=700x161
2026-12-02 09:25:10 UTC  CROP  P25 P25_c01.jpg scan_box=606,2200,944,2282 size=700x170
2026-12-02 09:25:11 UTC  CROP  P27 P27_c01.jpg scan_box=405,2284,513,2337 size=700x344
2026-12-02 09:25:11 UTC  CROP  P28 P28_c01.jpg scan_box=991,2280,1101,2339 size=700x375
2026-12-02 09:26:40 UTC  CROP  P13 P13_c03.jpg scan_box=838,1201,1223,1286 size=700x155
2026-12-02 09:26:40 UTC  CROP  X01 X01_c01.jpg scan_box=1364,2175,1631,2259 size=700x220 on=G05
2026-12-02 09:26:40 UTC  CROP  P01 P01_c03.jpg scan_box=1131,71,1269,162 size=700x462
2026-12-02 09:27:47 UTC  READINGS  places=20 letters=40 seen_sha256=93f763cfe7b9b8925f20388f912a2fa1c18e7e93811a9fc63aca3631b7805d6a
2026-12-02 09:29:55 UTC  CROP  P19 P19_c02.jpg scan_box=467,1835,599,1896 size=700x323
2026-12-02 09:29:55 UTC  CROP  P21 P21_c02.jpg scan_box=1411,1880,1529,1928 size=700x285
2026-12-02 09:31:51 UTC  APPLY  places=20 changed=10 page_sha256=fce8b531861be154b5df01ec6725a61b8c89355661a9127fa1e02db2741b4e7c answers_sha256=d3ad52e3ea7586315f518f2e20c2e07263804bd85b2ead810f1a40afbbf17592 unknown_commands=0
2026-12-02 09:31:51 UTC  DONE  all conditions hold
2026-12-02 09:33:37 UTC  DONE  all conditions hold
```
