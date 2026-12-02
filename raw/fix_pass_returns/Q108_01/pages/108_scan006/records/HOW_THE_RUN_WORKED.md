# How the run worked: Q108_01_108_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q108_01_108_006

Page: cote 108, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:06:14 UTC  PLACES  places=19 pictures=2 his=0 placed_by_map=21
2026-12-02 12:07:51 UTC  CROP  P01 P01_c01.jpg scan_box=345,169,529,236 size=700x255
2026-12-02 12:07:51 UTC  CROP  P02 P02_c01.jpg scan_box=1220,152,1390,229 size=700x317
2026-12-02 12:07:51 UTC  CROP  P03 P03_c01.jpg scan_box=537,218,607,287 size=700x690
2026-12-02 12:07:52 UTC  CROP  P04 P04_c01.jpg scan_box=620,217,762,280 size=700x311
2026-12-02 12:07:52 UTC  CROP  P06 P06_c01.jpg scan_box=1280,206,1469,291 size=700x315
2026-12-02 12:07:53 UTC  CROP  P07 P07_c01.jpg scan_box=440,294,566,350 size=700x311
2026-12-02 12:07:53 UTC  CROP  P08 P08_c01.jpg scan_box=580,270,846,349 size=700x208
2026-12-02 12:07:53 UTC  CROP  P09 P09_c01.jpg scan_box=895,61,1296,115 size=700x94
2026-12-02 12:07:54 UTC  CROP  P09 P09_c02.jpg scan_box=902,101,1315,165 size=700x108
2026-12-02 12:07:54 UTC  CROP  P10 P10_c01.jpg scan_box=1181,254,1510,340 size=700x183
2026-12-02 12:07:55 UTC  CROP  P11 P11_c01.jpg scan_box=493,342,739,434 size=700x262
2026-12-02 12:07:55 UTC  CROP  P12 P12_c01.jpg scan_box=185,430,427,508 size=700x226 on=G02
2026-12-02 12:09:07 UTC  CROP  P13 P13_c01.jpg scan_box=650,409,1002,486 size=700x153 on=G02
2026-12-02 12:09:08 UTC  CROP  P14 P14_c01.jpg scan_box=234,484,381,550 size=700x314 on=G02
2026-12-02 12:09:08 UTC  CROP  P15 P15_c01.jpg scan_box=556,456,969,531 size=700x127 on=G02
2026-12-02 12:09:09 UTC  CROP  P16 P16_c01.jpg scan_box=1021,439,1492,548 size=700x162
2026-12-02 12:09:09 UTC  CROP  P17 P17_c01.jpg scan_box=188,500,824,633 size=700x146
2026-12-02 12:09:09 UTC  CROP  P18 P18_c01.jpg scan_box=527,616,685,685 size=700x306
2026-12-02 12:09:10 UTC  CROP  P19 P19_c01.jpg scan_box=857,584,1036,665 size=700x317
2026-12-02 12:09:10 UTC  CROP  P21 P21_c01.jpg scan_box=789,710,1090,813 size=700x240
2026-12-02 12:10:31 UTC  READINGS  places=19 letters=38 seen_sha256=d4876bef7ee803b85fed45ce3749e509e2ef2cd8073eff06d93fe3676d96794c
2026-12-02 12:13:24 UTC  CROP  X01 X01_c01.jpg scan_box=993,480,1276,536 size=700x139 on=G02
2026-12-02 12:16:36 UTC  APPLY  places=19 changed=10 page_sha256=ddb11ea969da155116b96f7f8f790803f3f147a17dd74569a6ee02c51f6f3156 answers_sha256=279162bbefdf49169b7eaf03070cbadf5435e6e97c88e23b0945b2d8b2fadd0b unknown_commands=0
2026-12-02 12:16:36 UTC  DONE  all conditions hold
2026-12-02 12:21:14 UTC  DONE  all conditions hold
```
