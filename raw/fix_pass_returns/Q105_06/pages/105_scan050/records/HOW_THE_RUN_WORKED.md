# How the run worked: Q105_06_105_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_06_105_050

Page: cote 105, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:52:33 UTC  PLACES  places=21 pictures=3 his=0 placed_by_map=19
2026-12-02 08:53:57 UTC  CROP  P01 P01_c01.jpg scan_box=507,26,724,146 size=700x387
2026-12-02 08:53:58 UTC  CROP  P02 P02_c01.jpg scan_box=274,170,627,299 size=700x256
2026-12-02 08:53:58 UTC  CROP  P02 P02_c02.jpg scan_box=764,151,951,350 size=658x700
2026-12-02 08:53:58 UTC  CROP  P03 P03_c01.jpg scan_box=289,410,396,479 size=700x451
2026-12-02 08:53:58 UTC  CROP  P04 P04_c01.jpg scan_box=492,392,555,465 size=604x700
2026-12-02 08:53:58 UTC  CROP  P05 P05_c01.jpg scan_box=277,505,541,738 size=700x618
2026-12-02 08:53:59 UTC  CROP  P06 P06_c01.jpg scan_box=845,591,1188,694 size=700x210
2026-12-02 08:53:59 UTC  CROP  P06 P06_c02.jpg scan_box=706,557,964,654 size=700x263
2026-12-02 08:53:59 UTC  CROP  P07 P07_c01.jpg scan_box=1283,771,1492,858 size=700x291
2026-12-02 08:53:59 UTC  CROP  P08 P08_c01.jpg scan_box=243,823,485,935 size=700x324
2026-12-02 08:53:59 UTC  CROP  P08 P08_c02.jpg scan_box=530,744,825,1027 size=700x672
2026-12-02 08:53:59 UTC  CROP  P09 P09_c01.jpg scan_box=857,1024,1087,1128 size=700x317
2026-12-02 08:54:00 UTC  CROP  P10 P10_c01.jpg scan_box=713,1134,803,1227 size=677x700
2026-12-02 08:54:00 UTC  CROP  P11 P11_c01.jpg scan_box=727,1406,1063,1496 size=700x188
2026-12-02 08:54:00 UTC  CROP  P12 P12_c01.jpg scan_box=274,1644,675,1725 size=700x141
2026-12-02 08:54:00 UTC  CROP  P14 P14_c01.jpg scan_box=1066,1832,1502,1920 size=700x141
2026-12-02 08:54:00 UTC  CROP  P15 P15_c01.jpg scan_box=353,2025,567,2118 size=700x304
2026-12-02 08:54:00 UTC  CROP  P16 P16_c01.jpg scan_box=653,1989,1035,2088 size=700x181
2026-12-02 08:54:00 UTC  CROP  P17 P17_c01.jpg scan_box=1091,1995,1159,2073 size=610x700
2026-12-02 08:54:01 UTC  CROP  P18 P18_c01.jpg scan_box=963,2021,1423,2139 size=700x180
2026-12-02 08:54:01 UTC  CROP  P20 P20_c01.jpg scan_box=99,28,264,369 size=339x700 on=G01
2026-12-02 08:54:01 UTC  CROP  P22 P22_c01.jpg scan_box=144,1758,416,1972 size=700x551 on=G03
2026-12-02 09:00:30 UTC  READINGS  places=21 letters=40 seen_sha256=ca151c289c025d2c741580356579731938e6bed8761def12c95fb0300e9e157b
2026-12-02 09:02:11 UTC  CROP  X01 X01_c01.jpg scan_box=706,557,964,630 size=700x198 on=G02
2026-12-02 09:02:11 UTC  CROP  X02 X02_c01.jpg scan_box=786,1024,857,1113 size=558x700 on=G02
2026-12-02 09:02:11 UTC  CROP  X03 X03_c01.jpg scan_box=968,1500,1112,1590 size=700x437 on=G03
2026-12-02 09:02:11 UTC  CROP  P18 P18_c02.jpg scan_box=1122,2041,1532,2150 size=700x186
2026-12-02 09:03:49 UTC  APPLY  places=21 changed=15 page_sha256=f7114441f7675e7ea9c241255b36273c4304419894cdef7e4b063ccb54217d3c answers_sha256=11f32955f92fdcd60bb3fb5e3bafa7fa73cd382879ff6de976004b4515e1cdaa unknown_commands=0
2026-12-02 09:03:49 UTC  DONE  all conditions hold
2026-12-02 09:31:24 UTC  APPLY  places=21 changed=15 page_sha256=5a66a689367e083308f90a1613d3b878e110961da53534f99c1a0c91d7768373 answers_sha256=5fcbec47f5630eb21db7b6c2e3b6e770db402189f827be9e46169b9da2bcb3e6 unknown_commands=0
2026-12-02 09:31:24 UTC  DONE  all conditions hold
2026-12-02 09:32:07 UTC  DONE  all conditions hold
```
