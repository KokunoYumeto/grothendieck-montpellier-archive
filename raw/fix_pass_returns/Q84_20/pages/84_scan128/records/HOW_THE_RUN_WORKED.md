# How the run worked: Q84_20_84_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_20_84_128

Page: cote 84, scan 128. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:35 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=17
2026-12-02 11:42:46 UTC  CROP  P01 P01_c01.jpg scan_box=144,27,577,222 size=700x315
2026-12-02 11:42:46 UTC  CROP  P01 P01_c02.jpg scan_box=663,21,1206,138 size=700x151
2026-12-02 11:42:46 UTC  CROP  P02 P02_c01.jpg scan_box=159,254,246,366 size=544x700
2026-12-02 11:42:46 UTC  CROP  P03 P03_c01.jpg scan_box=471,252,873,451 size=700x347
2026-12-02 11:42:47 UTC  CROP  P03 P03_c02.jpg scan_box=881,248,1383,469 size=700x308
2026-12-02 11:42:47 UTC  CROP  P04 P04_c01.jpg scan_box=175,418,491,530 size=700x248
2026-12-02 11:42:47 UTC  CROP  P05 P05_c01.jpg scan_box=169,575,751,709 size=700x161
2026-12-02 11:42:47 UTC  CROP  P05 P05_c02.jpg scan_box=755,568,1087,708 size=700x295
2026-12-02 11:42:48 UTC  CROP  P07 P07_c01.jpg scan_box=104,1067,700,1245 size=700x209
2026-12-02 11:42:48 UTC  CROP  P07 P07_c02.jpg scan_box=115,1217,1121,1454 size=700x165
2026-12-02 11:42:48 UTC  CROP  P08 P08_c01.jpg scan_box=193,1513,859,1636 size=700x129
2026-12-02 11:42:48 UTC  CROP  P09 P09_c01.jpg scan_box=104,1620,212,1724 size=700x674
2026-12-02 11:42:48 UTC  CROP  P10 P10_c01.jpg scan_box=195,1622,563,1729 size=700x204
2026-12-02 11:42:48 UTC  CROP  P11 P11_c01.jpg scan_box=293,1740,418,1849 size=700x610
2026-12-02 11:42:49 UTC  CROP  P12 P12_c01.jpg scan_box=938,1733,1064,1823 size=700x500
2026-12-02 11:42:49 UTC  CROP  P13 P13_c01.jpg scan_box=153,1821,246,1915 size=693x700
2026-12-02 11:42:49 UTC  CROP  P14 P14_c01.jpg scan_box=798,1821,1191,1995 size=700x310
2026-12-02 11:42:49 UTC  CROP  P15 P15_c01.jpg scan_box=649,1973,884,2057 size=700x250
2026-12-02 11:42:49 UTC  CROP  P16 P16_c01.jpg scan_box=1442,1978,1633,2063 size=700x312
2026-12-02 11:42:50 UTC  CROP  P17 P17_c01.jpg scan_box=525,2054,601,2163 size=488x700
2026-12-02 11:42:50 UTC  CROP  P18 P18_c01.jpg scan_box=1301,541,1672,808 size=700x504 on=G02
2026-12-02 11:42:50 UTC  CROP  P20 P20_c01.jpg scan_box=1073,1356,1629,1570 size=700x269 on=G04
2026-12-02 11:44:45 UTC  READINGS  places=18 letters=34 seen_sha256=e9bc9035cac761562fbcaac95db08c8dbc119df2c1bb61751c997a4a9f2a9337
2026-12-02 11:46:32 UTC  CROP  X01 X01_c01.jpg scan_box=1334,1012,1674,1240 size=700x469 on=G03
2026-12-02 11:48:29 UTC  APPLY  places=18 changed=14 page_sha256=95b4e0c7abb738ca291817ea40d9ad88d2bde80064dc5ec643562e780bb53528 answers_sha256=856f9325dd719ed2f8d9a599bbcdef6940edd265b9bad92320cdd924182a481b unknown_commands=0
2026-12-02 11:48:29 UTC  DONE  all conditions hold
2026-12-02 11:56:19 UTC  APPLY  places=18 changed=14 page_sha256=96d7fcd853a6d5ca5feda6dcca98bbf7216cbd8ab0ec7ba2976fbcff46d834b4 answers_sha256=362d527be4af56a34b00a565bd5aa674f4f52f20eddd3c157ea3e2e182868922 unknown_commands=0
2026-12-02 11:56:19 UTC  DONE  all conditions hold
2026-12-02 11:57:12 UTC  DONE  all conditions hold
```
