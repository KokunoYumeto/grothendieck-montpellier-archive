# How the run worked: Q156x3s_03_156-3_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_03_156-3_029

Page: cote 156-3, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:39:19 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=32
2026-12-02 15:40:39 UTC  CROP  P03 P03_c01.jpg scan_box=822,191,1607,285 size=700x84
2026-12-02 15:40:39 UTC  CROP  P06 P06_c01.jpg scan_box=382,402,585,480 size=700x269
2026-12-02 15:40:39 UTC  CROP  P10 P10_c01.jpg scan_box=1150,487,1560,564 size=700x131
2026-12-02 15:40:40 UTC  CROP  P11 P11_c01.jpg scan_box=318,566,403,646 size=700x659
2026-12-02 15:40:40 UTC  CROP  P12 P12_c01.jpg scan_box=749,557,864,626 size=700x420
2026-12-02 15:40:40 UTC  CROP  P13 P13_c01.jpg scan_box=516,658,936,746 size=700x147
2026-12-02 15:40:40 UTC  CROP  P14 P14_c01.jpg scan_box=938,717,1030,809 size=700x700
2026-12-02 15:40:40 UTC  CROP  P15 P15_c01.jpg scan_box=1057,715,1150,810 size=685x700
2026-12-02 15:40:40 UTC  CROP  P17 P17_c01.jpg scan_box=573,830,685,904 size=700x462
2026-12-02 15:40:41 UTC  CROP  P18 P18_c01.jpg scan_box=701,803,803,904 size=700x693
2026-12-02 15:40:41 UTC  CROP  P21 P21_c01.jpg scan_box=820,1423,1070,1544 size=700x339
2026-12-02 15:40:41 UTC  CROP  P23 P23_c01.jpg scan_box=836,1575,1123,1658 size=700x202
2026-12-02 15:40:41 UTC  CROP  P28 P28_c01.jpg scan_box=240,2082,796,2187 size=700x132
2026-12-02 15:40:41 UTC  CROP  P30 P30_c01.jpg scan_box=1269,2169,1375,2256 size=700x575
2026-12-02 15:40:41 UTC  CROP  P32 P32_c01.jpg scan_box=1064,2250,1312,2322 size=700x203
2026-12-02 15:40:42 UTC  CROP  X01 X01_c01.jpg scan_box=541,993,829,1082 size=700x216 on=G02
2026-12-02 15:41:45 UTC  CROP  P19 P19_c01.jpg scan_box=824,980,1108,1068 size=700x217
2026-12-02 15:42:34 UTC  READINGS  places=15 letters=15 seen_sha256=d6863dfdf1aba938680f1779aeec6f9594e86a4c69253784b6711dfda2784464
2026-12-02 15:45:09 UTC  CROP  X02 X02_c01.jpg scan_box=283,2278,439,2337 size=700x265 on=G05
2026-12-02 15:46:42 UTC  APPLY  places=15 changed=13 page_sha256=610b2f28ce93308bc0964347d7aff270bbff58450e9b3b415009e173e8afba77 answers_sha256=e1571156093f888ef5f0e8900d02ccf951800300675468e3f3cae3ed6f07c783 unknown_commands=0
2026-12-02 15:46:42 UTC  DONE  all conditions hold
```
