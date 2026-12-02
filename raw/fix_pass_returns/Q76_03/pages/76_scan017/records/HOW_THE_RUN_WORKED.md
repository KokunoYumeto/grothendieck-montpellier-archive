# How the run worked: Q76_03_76_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_03_76_017

Page: cote 76, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 10:02:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:42:50 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=15
2026-12-02 09:43:36 UTC  CROP  P01 P01_c01.jpg scan_box=237,17,688,103 size=700x133
2026-12-02 09:43:36 UTC  CROP  P02 P02_c01.jpg scan_box=576,167,798,263 size=700x303
2026-12-02 09:43:37 UTC  CROP  P03 P03_c01.jpg scan_box=1218,260,1410,336 size=700x277
2026-12-02 09:43:37 UTC  CROP  P04 P04_c01.jpg scan_box=1516,267,1665,360 size=700x437
2026-12-02 09:43:37 UTC  CROP  P07 P07_c01.jpg scan_box=696,760,878,853 size=700x358
2026-12-02 09:43:37 UTC  CROP  P09 P09_c01.jpg scan_box=713,984,785,1050 size=700x642
2026-12-02 09:43:37 UTC  CROP  P10 P10_c01.jpg scan_box=683,1143,1023,1224 size=700x167
2026-12-02 09:43:38 UTC  CROP  P11 P11_c01.jpg scan_box=694,1243,789,1324 size=700x597
2026-12-02 09:43:38 UTC  CROP  P12 P12_c01.jpg scan_box=174,1779,508,1893 size=700x239
2026-12-02 09:43:38 UTC  CROP  P12 P12_c02.jpg scan_box=653,1921,896,2019 size=700x282
2026-12-02 09:43:38 UTC  CROP  P12 P12_c03.jpg scan_box=733,2007,1003,2059 size=700x135
2026-12-02 09:43:38 UTC  CROP  P13 P13_c01.jpg scan_box=996,2057,1379,2132 size=700x137
2026-12-02 09:43:38 UTC  CROP  P15 P15_c01.jpg scan_box=653,2158,777,2218 size=700x339
2026-12-02 09:44:53 UTC  READINGS  places=12 letters=23 seen_sha256=bd158709059add1b092b81bb294cab157f1ca4163d74ad29d7c7412834df479c
2026-12-02 09:46:11 UTC  CROP  X01 X01_c01.jpg scan_box=247,1508,702,1604 size=700x148 on=page.jpg
2026-12-02 09:46:12 UTC  CROP  P12 P12_c04.jpg scan_box=304,1788,380,1850 size=700x571
2026-12-02 09:46:12 UTC  CROP  P04 P04_c02.jpg scan_box=1520,269,1666,360 size=700x436
2026-12-02 09:47:28 UTC  APPLY  places=12 changed=5 page_sha256=e9da35738740a83faf536cc7a265150a8dc37271dac98acbd769b9c63c9f14f0 answers_sha256=0d803b4f105f27ba6674b660f619435f142785dd40201d2a403661f93c8ce562 unknown_commands=0
2026-12-02 09:47:28 UTC  DONE  all conditions hold
2026-12-02 10:02:52 UTC  DONE  all conditions hold
```
