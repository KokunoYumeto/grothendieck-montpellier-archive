# How the run worked: Q62_03_62_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_03_62_069

Page: cote 62, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:06 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=16
2026-12-02 11:46:18 UTC  CROP  P01 P01_c01.jpg scan_box=710,149,893,221 size=700x275
2026-12-02 11:46:18 UTC  CROP  P01 P01_c02.jpg scan_box=1381,160,1612,250 size=700x273
2026-12-02 11:46:18 UTC  CROP  P02 P02_c01.jpg scan_box=379,444,891,745 size=700x412
2026-12-02 11:46:18 UTC  CROP  P02 P02_c02.jpg scan_box=199,914,602,1286 size=700x646
2026-12-02 11:46:18 UTC  CROP  P02 P02_c03.jpg scan_box=664,902,1075,1300 size=700x678
2026-12-02 11:46:19 UTC  CROP  P02 P02_c04.jpg scan_box=1177,1108,1552,1321 size=700x398
2026-12-02 11:46:19 UTC  CROP  P03 P03_c01.jpg scan_box=211,1372,508,1465 size=700x219
2026-12-02 11:46:19 UTC  CROP  P04 P04_c01.jpg scan_box=921,1388,1015,1450 size=700x462
2026-12-02 11:46:19 UTC  CROP  P05 P05_c01.jpg scan_box=721,1419,1245,1509 size=700x120
2026-12-02 11:46:20 UTC  CROP  P06 P06_c01.jpg scan_box=1347,1355,1662,1482 size=700x282
2026-12-02 11:46:20 UTC  CROP  P07 P07_c01.jpg scan_box=300,1477,581,1544 size=700x167
2026-12-02 11:46:20 UTC  CROP  P08 P08_c01.jpg scan_box=233,1564,373,1634 size=700x350
2026-12-02 11:46:20 UTC  CROP  P11 P11_c01.jpg scan_box=532,1681,893,1799 size=700x229
2026-12-02 11:46:21 UTC  CROP  P12 P12_c01.jpg scan_box=1358,1701,1422,1769 size=659x700
2026-12-02 11:46:21 UTC  CROP  P13 P13_c01.jpg scan_box=250,1785,419,1852 size=700x278
2026-12-02 11:46:21 UTC  CROP  P14 P14_c01.jpg scan_box=1280,1790,1610,1856 size=700x140
2026-12-02 11:46:21 UTC  CROP  P16 P16_c01.jpg scan_box=441,1874,838,1997 size=700x217
2026-12-02 11:46:21 UTC  CROP  P16 P16_c02.jpg scan_box=927,1907,1570,1992 size=700x93
2026-12-02 11:48:07 UTC  READINGS  places=13 letters=26 seen_sha256=4d8fd1ca3842d0811302e8eb87d78e2664ddda79eebdafbce2842830e7bb117c
2026-12-02 11:54:12 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 11:54:48 UTC  APPLY  places=13 changed=4 page_sha256=2fdc9030fa6233542e14a80994a55c5c9627e9a59c05c8e907ae76a7efa41400 answers_sha256=e6f10c86a6a47274ea9536d9b6708348e1733cb819cb7a9b7d0eddeab90d66a0 unknown_commands=0
2026-12-02 11:54:48 UTC  DONE  all conditions hold
2026-12-02 12:02:21 UTC  DONE  all conditions hold
```
