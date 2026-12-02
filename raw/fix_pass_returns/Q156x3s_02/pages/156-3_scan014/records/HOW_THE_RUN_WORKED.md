# How the run worked: Q156x3s_02_156-3_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_02_156-3_014

Page: cote 156-3, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:40:56 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=14
2026-12-02 15:42:14 UTC  CROP  P01 P01_c01.jpg scan_box=546,252,932,346 size=700x170
2026-12-02 15:42:14 UTC  CROP  P02 P02_c01.jpg scan_box=1018,487,1179,581 size=700x409
2026-12-02 15:42:14 UTC  CROP  P03 P03_c01.jpg scan_box=1170,446,1570,571 size=700x219
2026-12-02 15:42:14 UTC  CROP  P04 P04_c01.jpg scan_box=453,863,626,953 size=700x364
2026-12-02 15:42:15 UTC  CROP  P05 P05_c01.jpg scan_box=370,957,526,1075 size=700x529
2026-12-02 15:42:15 UTC  CROP  P06 P06_c01.jpg scan_box=1431,919,1648,1010 size=700x294
2026-12-02 15:42:15 UTC  CROP  P07 P07_c01.jpg scan_box=441,1049,550,1116 size=700x430
2026-12-02 15:42:15 UTC  CROP  P09 P09_c01.jpg scan_box=629,1160,875,1238 size=700x222
2026-12-02 15:42:15 UTC  CROP  P10 P10_c01.jpg scan_box=967,1068,1602,1200 size=700x146
2026-12-02 15:42:15 UTC  CROP  P12 P12_c01.jpg scan_box=535,1957,673,2032 size=700x380
2026-12-02 15:42:16 UTC  CROP  P14 P14_c01.jpg scan_box=1437,2237,1667,2294 size=700x173
2026-12-02 15:43:18 UTC  READINGS  places=11 letters=12 seen_sha256=899576a92a54a925bf3993c62ea3821efc86b5ece02bb83d651bbead4fc22f33
2026-12-02 15:44:01 UTC  CROP  X01 X01_c01.jpg scan_box=1053,2029,1338,2117 size=700x216 on=G05
2026-12-02 15:44:01 UTC  CROP  P11 P11_c01.jpg scan_box=725,1800,925,1869 size=700x242 on=G05
2026-12-02 15:45:41 UTC  APPLY  places=11 changed=5 page_sha256=7213c513ce577678c35a21dd67fb9b1fb543352966a3b9998db4f1fc21e8705f answers_sha256=1d92211c03e706baa61a5dd150cfb75bc405f8ca20f63dce7fb6c50e2459495b unknown_commands=0
2026-12-02 15:45:41 UTC  DONE  all conditions hold
```
