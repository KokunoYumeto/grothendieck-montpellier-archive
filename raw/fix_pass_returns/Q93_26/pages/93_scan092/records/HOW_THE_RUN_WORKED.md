# How the run worked: Q93_26_93_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_26_93_092

Page: cote 93, scan 92. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:50 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=24
2026-12-02 08:54:46 UTC  CROP  P01 P01_c01.jpg scan_box=238,44,544,117 size=700x167
2026-12-02 08:54:46 UTC  CROP  P03 P03_c01.jpg scan_box=418,119,724,200 size=700x185
2026-12-02 08:54:46 UTC  CROP  P03 P03_c02.jpg scan_box=734,108,962,200 size=700x282
2026-12-02 08:54:47 UTC  CROP  P05 P05_c01.jpg scan_box=366,370,579,440 size=700x230
2026-12-02 08:54:47 UTC  CROP  P06 P06_c01.jpg scan_box=897,446,1135,511 size=700x191
2026-12-02 08:54:47 UTC  CROP  P07 P07_c01.jpg scan_box=390,517,537,604 size=700x414
2026-12-02 08:54:47 UTC  CROP  P08 P08_c01.jpg scan_box=950,493,1146,578 size=700x304
2026-12-02 08:54:47 UTC  CROP  P10 P10_c01.jpg scan_box=1031,652,1271,749 size=700x283
2026-12-02 08:54:47 UTC  CROP  P11 P11_c01.jpg scan_box=1092,762,1214,828 size=700x379
2026-12-02 08:54:48 UTC  CROP  P13 P13_c01.jpg scan_box=654,874,759,945 size=700x473
2026-12-02 08:54:48 UTC  CROP  P14 P14_c01.jpg scan_box=1031,958,1317,1020 size=700x152
2026-12-02 08:54:48 UTC  CROP  P15 P15_c01.jpg scan_box=440,1036,835,1124 size=700x156
2026-12-02 08:54:48 UTC  CROP  P16 P16_c01.jpg scan_box=291,1128,625,1212 size=700x176
2026-12-02 08:54:48 UTC  CROP  P17 P17_c01.jpg scan_box=607,1199,817,1286 size=700x290
2026-12-02 08:54:48 UTC  CROP  P21 P21_c01.jpg scan_box=535,1615,907,1730 size=700x216
2026-12-02 08:54:48 UTC  CROP  P22 P22_c01.jpg scan_box=1172,1665,1430,1794 size=700x350
2026-12-02 08:54:49 UTC  CROP  P23 P23_c01.jpg scan_box=825,1887,1216,1974 size=700x156
2026-12-02 08:54:49 UTC  CROP  P24 P24_c01.jpg scan_box=505,1988,688,2174 size=689x700
2026-12-02 08:54:49 UTC  CROP  P24 P24_c02.jpg scan_box=693,1982,875,2062 size=700x308
2026-12-02 08:54:49 UTC  CROP  P24 P24_c03.jpg scan_box=841,1975,1093,2142 size=700x464
2026-12-02 08:56:19 UTC  CROP  P24 P24_c04.jpg scan_box=879,2058,939,2121 size=667x700
2026-12-02 08:56:19 UTC  CROP  X01 X01_c01.jpg scan_box=1199,771,1290,833 size=700x477 on=G02
2026-12-02 08:56:19 UTC  CROP  X02 X02_c01.jpg scan_box=719,1452,843,1529 size=700x435 on=G05
2026-12-02 08:56:50 UTC  READINGS  places=17 letters=34 seen_sha256=444f82463273c2ac99183b298209974d272e3120177cdc44e00bd0711747fdf5
2026-12-02 08:59:01 UTC  APPLY  places=17 changed=13 page_sha256=328aba76079ecc45efcf12e98de4bc56c09e5be85cf1dff1517bf2b465f1ec68 answers_sha256=ea702da22ca7a8858c18543addef1b0fd79d4d8d4ec5d9286cb55a0e10b80bbf unknown_commands=0
2026-12-02 08:59:01 UTC  DONE  all conditions hold
2026-12-02 09:06:41 UTC  DONE  all conditions hold
```
