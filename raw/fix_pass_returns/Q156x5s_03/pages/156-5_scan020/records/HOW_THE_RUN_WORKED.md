# How the run worked: Q156x5s_03_156-5_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_03_156-5_020

Page: cote 156-5, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 15 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:39 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=24
2026-12-02 15:48:05 UTC  CROP  P01 P01_c01.jpg scan_box=959,213,1162,287 size=700x255
2026-12-02 15:48:05 UTC  CROP  P02 P02_c01.jpg scan_box=404,378,885,487 size=700x159
2026-12-02 15:48:05 UTC  CROP  P03 P03_c01.jpg scan_box=406,490,680,593 size=700x263
2026-12-02 15:48:05 UTC  CROP  P04 P04_c01.jpg scan_box=850,480,969,565 size=700x500
2026-12-02 15:48:05 UTC  CROP  P05 P05_c01.jpg scan_box=1168,481,1426,553 size=700x195
2026-12-02 15:48:06 UTC  CROP  P06 P06_c01.jpg scan_box=971,628,1269,743 size=700x270
2026-12-02 15:48:06 UTC  CROP  P07 P07_c01.jpg scan_box=443,744,712,870 size=700x328
2026-12-02 15:48:06 UTC  CROP  P09 P09_c01.jpg scan_box=741,832,1014,923 size=700x233
2026-12-02 15:48:06 UTC  CROP  P10 P10_c01.jpg scan_box=1263,835,1401,922 size=700x441
2026-12-02 15:48:06 UTC  CROP  P11 P11_c01.jpg scan_box=607,971,869,1041 size=700x187
2026-12-02 15:48:06 UTC  CROP  P12 P12_c01.jpg scan_box=1025,919,1223,1018 size=700x350
2026-12-02 15:48:07 UTC  CROP  P14 P14_c01.jpg scan_box=590,1325,671,1410 size=667x700
2026-12-02 15:48:07 UTC  CROP  P15 P15_c01.jpg scan_box=682,1306,1051,1404 size=700x186
2026-12-02 15:48:07 UTC  CROP  P18 P18_c01.jpg scan_box=1383,1686,1463,1766 size=700x700
2026-12-02 15:48:07 UTC  CROP  P19 P19_c01.jpg scan_box=471,2085,717,2163 size=700x222
2026-12-02 15:48:07 UTC  CROP  P22 P22_c01.jpg scan_box=277,2214,474,2290 size=700x270
2026-12-02 15:48:07 UTC  CROP  P23 P23_c01.jpg scan_box=238,2269,510,2341 size=700x185
2026-12-02 15:48:07 UTC  CROP  P24 P24_c01.jpg scan_box=1044,2224,1367,2298 size=700x160
2026-12-02 15:48:08 UTC  CROP  P25 P25_c01.jpg scan_box=20,2135,256,2341 size=700x611 on=G05
2026-12-02 15:49:01 UTC  READINGS  places=19 letters=23 seen_sha256=81d3c44576c12e663621830eacd47aa290d894606fef161bc386fb6c19080a62
2026-12-02 15:50:34 UTC  CROP  X01 X01_c01.jpg scan_box=267,1712,577,1798 size=700x194 on=G04
2026-12-02 15:50:34 UTC  CROP  P02 P02_c02.jpg scan_box=533,387,782,487 size=700x281
2026-12-02 15:50:34 UTC  CROP  P03 P03_c02.jpg scan_box=675,501,806,579 size=700x417
2026-12-02 15:51:47 UTC  APPLY  places=19 changed=16 page_sha256=c996965766c62f4fe47f7460180e31009465a0dc57629fe6d86d7dd0ac7fdf64 answers_sha256=2a689bbcd805bd9356f8f6599dcc31c8b7cd764a15299c8a0702fa8fe3641122 unknown_commands=0
2026-12-02 15:51:47 UTC  DONE  all conditions hold
```
