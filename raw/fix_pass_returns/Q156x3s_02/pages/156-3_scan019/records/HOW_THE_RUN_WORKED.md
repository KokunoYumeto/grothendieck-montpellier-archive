# How the run worked: Q156x3s_02_156-3_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_02_156-3_019

Page: cote 156-3, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 15:54:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:59 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=15
2026-12-02 15:50:20 UTC  CROP  P02 P02_c01.jpg scan_box=943,376,1296,503 size=700x252
2026-12-02 15:50:20 UTC  CROP  P03 P03_c01.jpg scan_box=1070,640,1361,771 size=700x315
2026-12-02 15:50:20 UTC  CROP  P04 P04_c01.jpg scan_box=200,544,376,747 size=607x700
2026-12-02 15:50:20 UTC  CROP  P07 P07_c01.jpg scan_box=494,1090,1089,1236 size=700x172
2026-12-02 15:50:21 UTC  CROP  P09 P09_c01.jpg scan_box=364,1229,888,1367 size=700x184
2026-12-02 15:50:21 UTC  CROP  P10 P10_c01.jpg scan_box=877,1368,1180,1482 size=700x263
2026-12-02 15:50:21 UTC  CROP  P11 P11_c01.jpg scan_box=833,1571,956,1700 size=667x700
2026-12-02 15:50:21 UTC  CROP  P12 P12_c01.jpg scan_box=703,1785,884,1915 size=700x503
2026-12-02 15:50:21 UTC  CROP  P16 P16_c01.jpg scan_box=484,819,697,1079 size=573x700 on=G03
2026-12-02 15:50:21 UTC  CROP  P18 P18_c01.jpg scan_box=19,1469,423,2334 size=327x700
2026-12-02 15:50:22 UTC  CROP  X01 X01_c01.jpg scan_box=864,2193,1089,2327 size=700x417 on=G05
2026-12-02 15:50:22 UTC  CROP  X01 X01_c02.jpg scan_box=1296,2170,1475,2272 size=700x399 on=G05
2026-12-02 15:51:22 UTC  CROP  P15 P15_c01.jpg scan_box=323,2206,575,2309 size=700x286
2026-12-02 15:52:37 UTC  READINGS  places=10 letters=10 seen_sha256=4a111b37fa0b605ec6f170c0ecb3241ac4db583fab17c4aa99646c31e0e53aa4
2026-12-02 15:54:10 UTC  APPLY  places=10 changed=5 page_sha256=4d475c8f9c70aaca3ce6ea6dc9362fbe47174bdbce8a5d1909ddc61065abc470 answers_sha256=1268bd55700192810edd3370acbb7a348da696edf074baee17fc5ff81790f2b1 unknown_commands=0
2026-12-02 15:54:10 UTC  DONE  all conditions hold
```
