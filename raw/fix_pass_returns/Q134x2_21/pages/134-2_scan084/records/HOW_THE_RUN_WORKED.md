# How the run worked: Q134x2_21_134-2_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_21_134-2_084

Page: cote 134-2, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 08:49:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 9 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:11:07 UTC  PLACES  places=16 pictures=9 his=2 placed_by_map=30
2026-12-02 08:12:40 UTC  CROP  P01 P01_c01.jpg scan_box=555,132,616,181 size=700x562
2026-12-02 08:12:40 UTC  CROP  P02 P02_c01.jpg scan_box=201,238,243,287 size=600x700
2026-12-02 08:12:40 UTC  CROP  P05 P05_c01.jpg scan_box=1154,802,1290,866 size=700x329
2026-12-02 08:12:40 UTC  CROP  P10 P10_c01.jpg scan_box=1334,984,1393,1024 size=700x475
2026-12-02 08:12:41 UTC  CROP  P11 P11_c01.jpg scan_box=1431,985,1509,1024 size=700x350
2026-12-02 08:12:41 UTC  CROP  P12 P12_c01.jpg scan_box=264,1025,332,1075 size=700x515
2026-12-02 08:12:41 UTC  CROP  P15 P15_c01.jpg scan_box=1436,1424,1480,1473 size=629x700
2026-12-02 08:12:41 UTC  CROP  P16 P16_c01.jpg scan_box=902,1454,989,1525 size=700x571
2026-12-02 08:12:41 UTC  CROP  P17 P17_c01.jpg scan_box=498,1561,610,1629 size=700x425
2026-12-02 08:12:41 UTC  CROP  P20 P20_c01.jpg scan_box=1507,1783,1599,1837 size=700x411
2026-12-02 08:12:42 UTC  CROP  P23 P23_c01.jpg scan_box=356,2050,537,2093 size=700x166
2026-12-02 08:12:42 UTC  CROP  P24 P24_c01.jpg scan_box=893,2048,1062,2094 size=700x191
2026-12-02 08:12:42 UTC  CROP  P25 P25_c01.jpg scan_box=359,2091,532,2150 size=700x239
2026-12-02 08:12:42 UTC  CROP  P27 P27_c01.jpg scan_box=1557,2154,1681,2202 size=700x271
2026-12-02 08:12:42 UTC  CROP  P30 P30_c01.jpg scan_box=1444,2205,1515,2249 size=700x434
2026-12-02 08:13:58 UTC  READINGS  places=16 letters=30 seen_sha256=bbf0472daeab678fa8df1e993296eb044558f6e950bf00c3c53538da579dd446
2026-12-02 08:17:03 UTC  APPLY  places=16 changed=8 page_sha256=06c6c8b918856e429ce5e6c4b768781b2da3e2b86dcdf8117430868eb17c75bb answers_sha256=3a7a6fc34c752ce86ee3ac634b819c092377d7df4f13879ade7e3c645d31337b unknown_commands=0
2026-12-02 08:17:03 UTC  DONE  all conditions hold
2026-12-02 08:48:51 UTC  APPLY  places=16 changed=8 page_sha256=06c6c8b918856e429ce5e6c4b768781b2da3e2b86dcdf8117430868eb17c75bb answers_sha256=ca57c698e0666593e18a544351f305713a62286710f838c0ab93d8d2e2c0ced4 unknown_commands=0
2026-12-02 08:48:51 UTC  DONE  all conditions hold
2026-12-02 08:49:42 UTC  DONE  all conditions hold
```
