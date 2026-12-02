# How the run worked: Q133_03_133_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_03_133_024

Page: cote 133, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |

| decided by | places |
|---|---|
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:33 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 12:56:11 UTC  CROP  P01 P01_c01.jpg scan_box=1121,422,1242,498 size=700x440
2026-12-02 12:56:11 UTC  CROP  P02 P02_c01.jpg scan_box=676,571,1078,683 size=700x195
2026-12-02 12:56:11 UTC  CROP  P03 P03_c01.jpg scan_box=1027,676,1554,774 size=700x130
2026-12-02 12:56:11 UTC  CROP  P04 P04_c01.jpg scan_box=628,776,975,884 size=700x218
2026-12-02 12:56:11 UTC  CROP  P05 P05_c01.jpg scan_box=1008,778,1316,874 size=700x218
2026-12-02 12:56:12 UTC  CROP  P07 P07_c01.jpg scan_box=1119,1394,1313,1485 size=700x328
2026-12-02 12:56:12 UTC  CROP  P07 P07_c02.jpg scan_box=574,1399,950,1492 size=700x173
2026-12-02 12:56:12 UTC  CROP  P08 P08_c01.jpg scan_box=1423,1489,1594,1573 size=700x344
2026-12-02 12:56:12 UTC  CROP  P09 P09_c01.jpg scan_box=1209,1603,1641,1710 size=700x173
2026-12-02 12:56:12 UTC  CROP  P10 P10_c01.jpg scan_box=664,1826,1078,1943 size=700x198
2026-12-02 12:56:13 UTC  CROP  P11 P11_c01.jpg scan_box=757,1933,1060,2036 size=700x238
2026-12-02 12:56:13 UTC  CROP  P12 P12_c01.jpg scan_box=870,2033,1099,2135 size=700x312
2026-12-02 12:56:13 UTC  CROP  P13 P13_c01.jpg scan_box=845,2052,1288,2245 size=700x305
2026-12-02 12:57:32 UTC  READINGS  places=12 letters=24 seen_sha256=f66a0bd60bb354e54417efd7e6a30ec0c2da6776519a368bd58aa8c36cfe1e6d
2026-12-02 12:58:45 UTC  CROP  X01 X01_c01.jpg scan_box=1239,993,1619,1125 size=700x243 on=page.jpg
2026-12-02 12:58:45 UTC  CROP  X02 X02_c01.jpg scan_box=771,997,1219,1125 size=700x200 on=page.jpg
2026-12-02 12:58:45 UTC  CROP  X03 X03_c01.jpg scan_box=467,99,871,235 size=700x236 on=page.jpg
2026-12-02 13:00:38 UTC  APPLY  places=12 changed=12 page_sha256=7182eb74e55d7e6b591c99bef7984806c4bbdf3fb91be2e0354e1d67c0f328ab answers_sha256=9887f5476a32d558beb385bee6eaf1766c04b645c9b564a6dd6cb47bbad09ebc unknown_commands=0
2026-12-02 13:00:39 UTC  DONE  all conditions hold
2026-12-02 13:22:23 UTC  DONE  all conditions hold
2026-12-02 13:26:18 UTC  DONE  all conditions hold
```
