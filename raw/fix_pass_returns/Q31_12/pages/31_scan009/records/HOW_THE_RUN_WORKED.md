# How the run worked: Q31_12_31_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_12_31_009

Page: cote 31, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:39:23 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=20
2026-12-02 12:40:29 UTC  CROP  P02 P02_c01.jpg scan_box=1294,107,1472,179 size=700x283
2026-12-02 12:40:29 UTC  CROP  P03 P03_c01.jpg scan_box=246,202,460,271 size=700x226
2026-12-02 12:40:29 UTC  CROP  P05 P05_c01.jpg scan_box=421,319,657,447 size=700x380
2026-12-02 12:40:30 UTC  CROP  P05 P05_c02.jpg scan_box=447,455,526,512 size=700x505
2026-12-02 12:40:30 UTC  CROP  P06 P06_c01.jpg scan_box=568,465,931,585 size=700x231
2026-12-02 12:40:30 UTC  CROP  P09 P09_c01.jpg scan_box=1363,731,1509,823 size=700x441
2026-12-02 12:40:31 UTC  CROP  P09 P09_c02.jpg scan_box=248,878,668,971 size=700x155
2026-12-02 12:40:31 UTC  CROP  P10 P10_c01.jpg scan_box=1402,843,1643,931 size=700x256
2026-12-02 12:40:31 UTC  CROP  P15 P15_c01.jpg scan_box=713,1520,1026,1635 size=700x257
2026-12-02 12:40:31 UTC  CROP  P15 P15_c02.jpg scan_box=1029,1514,1317,1624 size=700x267
2026-12-02 12:40:32 UTC  CROP  P17 P17_c01.jpg scan_box=604,1699,676,1791 size=548x700
2026-12-02 12:40:32 UTC  CROP  P18 P18_c01.jpg scan_box=1030,1645,1185,1777 size=700x596
2026-12-02 12:40:32 UTC  CROP  P18 P18_c02.jpg scan_box=1303,1620,1658,1764 size=700x284
2026-12-02 12:40:33 UTC  CROP  P20 P20_c01.jpg scan_box=530,1921,802,2043 size=700x314 on=page.jpg
2026-12-02 12:41:36 UTC  CROP  P06 P06_c02.jpg scan_box=1125,325,1596,426 size=700x150
2026-12-02 12:41:37 UTC  READINGS  places=11 letters=21 seen_sha256=db16759e0803b8ae28e57294e29131436029d0bcf0f9b6009f27652701fea6f3
2026-12-02 12:43:54 UTC  APPLY  places=11 changed=4 page_sha256=2a926763eb34b160cbb44146f75740e50b50308b9df4967a35a62907162427cc answers_sha256=de25cee9f6982249fd88fa390a625245633eb9759ca19f157ce3287bc1a16dfc unknown_commands=0
2026-12-02 12:43:54 UTC  DONE  all conditions hold
2026-12-02 12:54:01 UTC  DONE  all conditions hold
```
