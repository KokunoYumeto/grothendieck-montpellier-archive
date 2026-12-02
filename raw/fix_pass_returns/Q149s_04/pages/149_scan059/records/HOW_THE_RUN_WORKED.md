# How the run worked: Q149s_04_149_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_04_149_059

Page: cote 149, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 15:54:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 6 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:06 UTC  PLACES  places=22 pictures=3 his=0 placed_by_map=24
2026-12-02 15:49:08 UTC  CROP  P01 P01_c01.jpg scan_box=280,64,419,164 size=700x504
2026-12-02 15:49:09 UTC  CROP  P02 P02_c01.jpg scan_box=593,104,937,165 size=700x124
2026-12-02 15:49:09 UTC  CROP  P03 P03_c01.jpg scan_box=1150,31,1260,146 size=670x700
2026-12-02 15:49:09 UTC  CROP  P04 P04_c01.jpg scan_box=500,145,590,233 size=700x684
2026-12-02 15:49:09 UTC  CROP  P05 P05_c01.jpg scan_box=828,145,1128,239 size=700x219
2026-12-02 15:49:09 UTC  CROP  P06 P06_c01.jpg scan_box=1395,235,1485,344 size=578x700
2026-12-02 15:49:09 UTC  CROP  P07 P07_c01.jpg scan_box=1234,366,1518,482 size=700x286
2026-12-02 15:49:10 UTC  CROP  P08 P08_c01.jpg scan_box=318,528,423,635 size=687x700
2026-12-02 15:49:10 UTC  CROP  P09 P09_c01.jpg scan_box=832,482,1053,615 size=700x421
2026-12-02 15:49:10 UTC  CROP  P10 P10_c01.jpg scan_box=902,616,1004,728 size=638x700
2026-12-02 15:49:10 UTC  CROP  P11 P11_c01.jpg scan_box=1120,615,1218,724 size=629x700
2026-12-02 15:49:10 UTC  CROP  P12 P12_c01.jpg scan_box=814,731,904,833 size=618x700
2026-12-02 15:49:10 UTC  CROP  P13 P13_c01.jpg scan_box=1047,718,1151,831 size=644x700
2026-12-02 15:49:10 UTC  CROP  P14 P14_c01.jpg scan_box=928,830,1033,938 size=681x700
2026-12-02 15:49:11 UTC  CROP  P15 P15_c01.jpg scan_box=1345,1024,1469,1132 size=700x610
2026-12-02 15:49:11 UTC  CROP  P16 P16_c01.jpg scan_box=1474,1025,1579,1130 size=700x700
2026-12-02 15:49:11 UTC  CROP  P17 P17_c01.jpg scan_box=620,1173,713,1269 size=678x700
2026-12-02 15:49:11 UTC  CROP  P18 P18_c01.jpg scan_box=943,1149,1038,1257 size=616x700
2026-12-02 15:49:11 UTC  CROP  P19 P19_c01.jpg scan_box=1148,1147,1249,1247 size=700x693
2026-12-02 15:49:12 UTC  CROP  P26 P26_c01.jpg scan_box=16,1593,343,2105 size=447x700 on=G03
2026-12-02 15:49:12 UTC  CROP  P28 P28_c01.jpg scan_box=794,34,863,93 size=700x599 on=G01
2026-12-02 15:49:12 UTC  CROP  P29 P29_c01.jpg scan_box=11,2266,727,2362 size=700x94 on=page.jpg
2026-12-02 15:50:27 UTC  CROP  P26 P26_c02.jpg scan_box=251,1611,331,1690 size=700x691 on=G03
2026-12-02 15:51:36 UTC  READINGS  places=22 letters=43 seen_sha256=d9783dd62d79ea2307550266b02971dd3bc9e3cb0475a1719cea35596241394f
2026-12-02 15:52:54 UTC  CROP  X01 X01_c01.jpg scan_box=1050,2170,1661,2358 size=700x215 on=page.jpg
2026-12-02 15:54:13 UTC  APPLY  places=22 changed=3 page_sha256=98e3281706d27ce5a3963abd82ce9a546b48d4e41360519f161f5de4fcc496bb answers_sha256=1b8e337ce40f73b9b7581b8e3d7b7a969de041da06d06fc5e50c96dbab65d8dd unknown_commands=0
2026-12-02 15:54:13 UTC  DONE  all conditions hold
```
