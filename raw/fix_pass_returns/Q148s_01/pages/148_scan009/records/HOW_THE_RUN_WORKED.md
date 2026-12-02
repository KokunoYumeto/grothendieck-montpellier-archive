# How the run worked: Q148s_01_148_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_01_148_009

Page: cote 148, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:54:19 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=15
2026-12-02 15:55:25 UTC  CROP  P02 P02_c01.jpg scan_box=1571,253,1644,323 size=700x671
2026-12-02 15:55:25 UTC  CROP  P03 P03_c01.jpg scan_box=1050,582,1614,787 size=700x254
2026-12-02 15:55:26 UTC  CROP  P03 P03_c02.jpg scan_box=1040,846,1602,1092 size=700x306
2026-12-02 15:55:26 UTC  CROP  P06 P06_c01.jpg scan_box=283,1186,341,1235 size=700x591
2026-12-02 15:55:26 UTC  CROP  P07 P07_c01.jpg scan_box=681,1112,1076,1244 size=700x234
2026-12-02 15:55:26 UTC  CROP  P08 P08_c01.jpg scan_box=655,1271,891,1399 size=700x380
2026-12-02 15:55:26 UTC  CROP  P10 P10_c01.jpg scan_box=350,1649,865,1748 size=700x135
2026-12-02 15:55:27 UTC  CROP  P11 P11_c01.jpg scan_box=237,1777,509,1872 size=700x244
2026-12-02 15:55:27 UTC  CROP  P12 P12_c01.jpg scan_box=991,1760,1108,1877 size=700x700
2026-12-02 15:55:27 UTC  CROP  P13 P13_c01.jpg scan_box=1132,1753,1428,1857 size=700x246
2026-12-02 15:55:27 UTC  CROP  P14 P14_c01.jpg scan_box=1499,1861,1591,1974 size=570x700
2026-12-02 15:55:27 UTC  CROP  P15 P15_c01.jpg scan_box=341,1979,586,2090 size=700x317
2026-12-02 15:55:27 UTC  CROP  P20 P20_c01.jpg scan_box=0,2209,136,2341 size=700x679 on=page.jpg
2026-12-02 15:56:17 UTC  READINGS  places=12 letters=19 seen_sha256=95a358da298dec1badf56156c89be4d23ed6bb469a51526524e1b50b7ba66abf
2026-12-02 15:57:34 UTC  CROP  P03 P03_c03.jpg scan_box=1350,760,1673,862 size=700x221
2026-12-02 15:58:31 UTC  APPLY  places=12 changed=5 page_sha256=f32bce289e45a33a060b663e3162334fcfc43664c3aa9addf83886c6b6dcb28b answers_sha256=ef3ef0587b821ac1c7b61ff13dccc31518c7b526e343c7f792af5b0430469c91 unknown_commands=0
2026-12-02 15:58:31 UTC  DONE  all conditions hold
```
