# How the run worked: Q135_02_135_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_02_135_014

Page: cote 135, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 2 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: P12 (none (G03 x0.90)), X03 (none (G06 x1.00)).

## The log

```
2026-12-02 09:23:12 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=24
2026-12-02 09:24:48 UTC  CROP  P01 P01_c01.jpg scan_box=275,24,414,125 size=700x509
2026-12-02 09:24:48 UTC  CROP  P04 P04_c01.jpg scan_box=1272,142,1470,224 size=700x290
2026-12-02 09:24:48 UTC  CROP  P07 P07_c01.jpg scan_box=528,509,610,561 size=700x444
2026-12-02 09:24:48 UTC  CROP  P07 P07_c02.jpg scan_box=753,489,923,555 size=700x272
2026-12-02 09:24:48 UTC  CROP  P08 P08_c01.jpg scan_box=302,564,560,642 size=700x212
2026-12-02 09:24:49 UTC  CROP  P09 P09_c01.jpg scan_box=792,739,1024,829 size=700x272
2026-12-02 09:24:49 UTC  CROP  P11 P11_c01.jpg scan_box=536,934,633,996 size=700x447
2026-12-02 09:24:49 UTC  CROP  P11 P11_c02.jpg scan_box=670,921,959,998 size=700x187
2026-12-02 09:24:49 UTC  CROP  P14 P14_c01.jpg scan_box=906,1204,1203,1296 size=700x217
2026-12-02 09:24:49 UTC  CROP  P15 P15_c01.jpg scan_box=1236,1205,1395,1279 size=700x326
2026-12-02 09:24:49 UTC  CROP  P16 P16_c01.jpg scan_box=377,1475,765,1553 size=700x141
2026-12-02 09:24:50 UTC  CROP  P17 P17_c01.jpg scan_box=1002,1661,1127,1775 size=700x638
2026-12-02 09:24:50 UTC  CROP  P18 P18_c01.jpg scan_box=172,1768,428,1870 size=700x279
2026-12-02 09:24:50 UTC  CROP  P19 P19_c01.jpg scan_box=544,1794,747,1867 size=700x252
2026-12-02 09:24:50 UTC  CROP  P20 P20_c01.jpg scan_box=695,1869,830,1957 size=700x456
2026-12-02 09:24:50 UTC  CROP  P23 P23_c01.jpg scan_box=527,2191,633,2264 size=700x482 on=G06
2026-12-02 09:24:50 UTC  CROP  P23 P23_c02.jpg scan_box=716,2202,928,2278 size=700x251 on=G06
2026-12-02 09:24:50 UTC  CROP  P24 P24_c01.jpg scan_box=958,2167,1423,2291 size=700x187
2026-12-02 09:24:51 UTC  CROP  X01 X01_c01.jpg scan_box=1155,413,1259,478 size=700x438 on=G01
2026-12-02 09:24:51 UTC  CROP  X02 X02_c01.jpg scan_box=1162,2110,1260,2159 size=700x350 on=G06
2026-12-02 09:25:54 UTC  READINGS  places=17 letters=32 seen_sha256=4de1af32b69aef09d7db8e3d617b1945c7875608e748fca1f268ff5ccf4b215a
2026-12-02 09:28:26 UTC  APPLY-STOPPED  out/extra.tsv, row 2: the text under `before` stands 2 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 09:28:47 UTC  APPLY  places=17 changed=11 page_sha256=a752e5abc1c7e8244a85ead5b35fd11bab0c3ccaedcf9f92c76dea3c6350d92c answers_sha256=4aa0b1c67576960973b822581ecece5a28167161bfa82bd5b502fa9a29d23a4f unknown_commands=0
2026-12-02 09:28:47 UTC  DONE  all conditions hold
2026-12-02 09:40:42 UTC  APPLY  places=17 changed=12 page_sha256=2be3153f254a4e72a85d7fea16a7d6cabef94ddc1445efdb31cef3ecbb43169b answers_sha256=6e72bc717afe4ea76906f3923b4a30d15d7c988273987553800a1d556ee04cf6 unknown_commands=0
2026-12-02 09:40:42 UTC  DONE  all conditions hold
2026-12-02 09:42:17 UTC  DONE  all conditions hold
```
