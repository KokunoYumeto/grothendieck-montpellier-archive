# How the run worked: Q59_04_59_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_04_59_027

Page: cote 59, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:43:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:09:10 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=28
2026-12-02 12:11:43 UTC  CROP  P03 P03_c01.jpg scan_box=272,350,445,418 size=700x275
2026-12-02 12:11:44 UTC  CROP  P04 P04_c01.jpg scan_box=466,319,518,370 size=700x687
2026-12-02 12:11:44 UTC  CROP  P06 P06_c01.jpg scan_box=957,326,1052,380 size=700x398
2026-12-02 12:11:44 UTC  CROP  P09 P09_c01.jpg scan_box=1360,507,1506,566 size=700x283
2026-12-02 12:11:44 UTC  CROP  P10 P10_c01.jpg scan_box=1343,574,1454,635 size=700x385
2026-12-02 12:11:44 UTC  CROP  P11 P11_c01.jpg scan_box=1421,732,1576,807 size=700x339
2026-12-02 12:11:45 UTC  CROP  P12 P12_c01.jpg scan_box=1291,827,1412,880 size=700x307
2026-12-02 12:11:45 UTC  CROP  P15 P15_c01.jpg scan_box=671,1333,859,1450 size=700x436
2026-12-02 12:11:45 UTC  CROP  P16 P16_c01.jpg scan_box=1387,1349,1485,1437 size=700x629
2026-12-02 12:11:45 UTC  CROP  P17 P17_c01.jpg scan_box=1179,1437,1453,1529 size=700x235
2026-12-02 12:11:46 UTC  CROP  P19 P19_c01.jpg scan_box=1295,1628,1360,1687 size=700x635
2026-12-02 12:11:46 UTC  CROP  P23 P23_c01.jpg scan_box=480,1954,961,2029 size=700x109
2026-12-02 12:11:46 UTC  CROP  P26 P26_c01.jpg scan_box=430,2039,747,2129 size=700x199
2026-12-02 12:11:46 UTC  CROP  P27 P27_c01.jpg scan_box=759,2044,900,2131 size=700x432
2026-12-02 12:11:46 UTC  CROP  P27 P27_c02.jpg scan_box=972,2043,1105,2131 size=700x463
2026-12-02 12:11:47 UTC  CROP  P28 P28_c01.jpg scan_box=1430,2050,1545,2116 size=700x402
2026-12-02 12:14:39 UTC  READINGS  places=16 letters=31 seen_sha256=f7e843cc2bba2f06baf789042ad655713e1b78248651a1a5c28a6a1c927b427d
2026-12-02 12:17:50 UTC  CROP  P09 P09_c02.jpg scan_box=1244,496,1374,561 size=700x350
2026-12-02 12:17:50 UTC  CROP  P28 P28_c02.jpg scan_box=1138,2042,1583,2131 size=700x140
2026-12-02 12:17:51 UTC  CROP  P14 P14_c01.jpg scan_box=1151,1268,1246,1338 size=700x516 on=G03
2026-12-02 12:17:51 UTC  CROP  X01 X01_c01.jpg scan_box=914,751,1254,904 size=700x315 on=G02
2026-12-02 12:21:20 UTC  CROP  X02 X02_c01.jpg scan_box=1140,2058,1477,2131 size=700x152 on=G05
2026-12-02 12:23:35 UTC  APPLY  places=16 changed=12 page_sha256=a2c6c060be8f84b6d20bc33dff9c50871a4143e6b2ef9063f138870ca3d95051 answers_sha256=10017d803230fe392f0aec176203c2fd8e9937c94731d3f91e6a197dc9c62527 unknown_commands=0
2026-12-02 12:23:36 UTC  DONE  all conditions hold
2026-12-02 12:43:34 UTC  DONE  all conditions hold
```
