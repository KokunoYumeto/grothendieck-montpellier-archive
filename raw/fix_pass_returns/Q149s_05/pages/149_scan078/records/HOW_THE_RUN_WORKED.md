# How the run worked: Q149s_05_149_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_05_149_078

Page: cote 149, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:59:37 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 16:00:42 UTC  CROP  P02 P02_c01.jpg scan_box=585,242,848,358 size=700x309
2026-12-02 16:00:43 UTC  CROP  P02 P02_c02.jpg scan_box=972,233,1262,358 size=700x302
2026-12-02 16:00:43 UTC  CROP  P03 P03_c01.jpg scan_box=931,402,1241,508 size=700x239
2026-12-02 16:00:43 UTC  CROP  P04 P04_c01.jpg scan_box=1269,449,1427,537 size=700x390
2026-12-02 16:00:44 UTC  CROP  P06 P06_c01.jpg scan_box=794,1125,1169,1228 size=700x192
2026-12-02 16:00:44 UTC  CROP  P08 P08_c01.jpg scan_box=331,1892,587,2016 size=700x339
2026-12-02 16:00:45 UTC  CROP  P10 P10_c01.jpg scan_box=539,2116,774,2202 size=700x256
2026-12-02 16:00:45 UTC  CROP  P12 P12_c01.jpg scan_box=755,2186,1183,2296 size=700x180
2026-12-02 16:00:46 UTC  CROP  P13 P13_c01.jpg scan_box=1354,2182,1460,2263 size=700x535
2026-12-02 16:00:46 UTC  CROP  P14 P14_c01.jpg scan_box=32,1822,373,2156 size=700x686 on=G04
2026-12-02 16:00:46 UTC  CROP  P15 P15_c01.jpg scan_box=1086,2040,1246,2191 size=700x661 on=G04
2026-12-02 16:00:47 UTC  CROP  P17 P17_c01.jpg scan_box=28,2296,101,2363 size=700x642 on=G04
2026-12-02 16:00:47 UTC  CROP  X01 X01_c01.jpg scan_box=321,354,1004,428 size=700x76 on=G02
2026-12-02 16:00:48 UTC  CROP  X02 X02_c01.jpg scan_box=1105,2062,1260,2199 size=700x619 on=G04
2026-12-02 16:03:05 UTC  CROP  P12 P12_c02.jpg scan_box=862,2188,954,2266 size=700x593
2026-12-02 16:03:51 UTC  READINGS  places=12 letters=16 seen_sha256=ab5616f5d8a4422e2d83950b14e5def350855f5b0398a508157c25833e0441da
2026-12-02 16:05:08 UTC  CROP  X03 X03_c01.jpg scan_box=919,1655,1095,1767 size=700x445 on=page.jpg
2026-12-02 16:05:09 UTC  CROP  X04 X04_c01.jpg scan_box=1078,1020,1160,1114 size=611x700 on=G03
2026-12-02 16:26:52 UTC  APPLY  places=12 changed=6 page_sha256=97ffdfbc3b3abaa648d30489320e8238cfc48b03bf8d38bda6e9065cc9174f39 answers_sha256=2865fd30eac923b98d087987b9bb7b68adc212801c4e97b1fcc4ddbe67a7336e unknown_commands=0
2026-12-02 16:26:52 UTC  DONE  all conditions hold
2026-12-02 16:35:53 UTC  DONE  all conditions hold
```
