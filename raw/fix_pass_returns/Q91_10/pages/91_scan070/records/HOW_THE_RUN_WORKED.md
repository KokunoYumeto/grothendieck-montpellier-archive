# How the run worked: Q91_10_91_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_10_91_070

Page: cote 91, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 12:50:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:39:19 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=14
2026-12-02 12:41:06 UTC  CROP  P01 P01_c01.jpg scan_box=357,40,709,127 size=700x173
2026-12-02 12:41:06 UTC  CROP  P02 P02_c01.jpg scan_box=313,180,645,301 size=700x255
2026-12-02 12:41:06 UTC  CROP  P03 P03_c01.jpg scan_box=1428,199,1688,298 size=700x267 on=G01
2026-12-02 12:41:07 UTC  CROP  P03 P03_c02.jpg scan_box=346,534,945,611 size=700x90
2026-12-02 12:41:07 UTC  CROP  P03 P03_c03.jpg scan_box=669,821,1129,901 size=700x122
2026-12-02 12:41:07 UTC  CROP  P03 P03_c04.jpg scan_box=338,882,519,993 size=700x429
2026-12-02 12:41:07 UTC  CROP  P06 P06_c01.jpg scan_box=363,1139,632,1214 size=700x195
2026-12-02 12:41:08 UTC  CROP  P07 P07_c01.jpg scan_box=696,1224,928,1330 size=700x320
2026-12-02 12:41:08 UTC  CROP  P08 P08_c01.jpg scan_box=931,1213,1214,1322 size=700x270
2026-12-02 12:41:08 UTC  CROP  P08 P08_c02.jpg scan_box=749,1348,858,1493 size=526x700
2026-12-02 12:41:08 UTC  CROP  P09 P09_c01.jpg scan_box=734,1501,870,1638 size=695x700
2026-12-02 12:41:09 UTC  CROP  P10 P10_c01.jpg scan_box=537,1673,634,1734 size=700x440
2026-12-02 12:41:09 UTC  CROP  P12 P12_c01.jpg scan_box=807,1958,1147,2025 size=700x138
2026-12-02 12:41:09 UTC  CROP  P14 P14_c01.jpg scan_box=426,2017,588,2086 size=700x298
2026-12-02 12:41:09 UTC  CROP  P15 P15_c01.jpg scan_box=1110,2149,1308,2207 size=700x205
2026-12-02 12:41:58 UTC  READINGS  places=11 letters=21 seen_sha256=dc78faf3a62ab40666bd08234e01d653f9be4d5e3c617ffcbc5b8ebf616b619b
2026-12-02 12:43:58 UTC  CROP  X01 X01_c01.jpg scan_box=1131,99,1245,178 size=700x485 on=G01
2026-12-02 12:43:58 UTC  CROP  X02 X02_c01.jpg scan_box=1183,205,1410,287 size=700x253 on=G01
2026-12-02 12:43:58 UTC  CROP  X03 X03_c01.jpg scan_box=596,990,836,1087 size=700x283 on=G03
2026-12-02 12:43:58 UTC  CROP  X04 X04_c01.jpg scan_box=1277,1737,1588,1839 size=700x230 on=G04
2026-12-02 12:43:59 UTC  CROP  X05 X05_c01.jpg scan_box=1610,1932,1752,2010 size=700x385 on=G04
2026-12-02 12:43:59 UTC  CROP  X06 X06_c01.jpg scan_box=1063,1949,1256,2017 size=700x247 on=G04
2026-12-02 12:43:59 UTC  CROP  X07 X07_c01.jpg scan_box=897,2076,1125,2143 size=700x206 on=G04
2026-12-02 12:43:59 UTC  CROP  X08 X08_c01.jpg scan_box=433,2137,786,2209 size=700x143 on=G05
2026-12-02 12:46:04 UTC  APPLY  places=11 changed=13 page_sha256=e574f194c70bb32943a188136934cf66d50ca920a8acfdf91f944b86b9984439 answers_sha256=6babe596a766567e33ff05e534f73199cb660f0c57e14e3d1571b39c56e7f895 unknown_commands=0
2026-12-02 12:46:04 UTC  DONE  all conditions hold
2026-12-02 12:50:02 UTC  DONE  all conditions hold
```
