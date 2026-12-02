# How the run worked: Q134x2_13_134-2_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_13_134-2_045

Page: cote 134-2, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 25 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |
| kept, without a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:16 UTC  PLACES  places=29 pictures=8 his=0 placed_by_map=40
2026-12-02 08:18:03 UTC  CROP  P05 P05_c01.jpg scan_box=195,227,280,277 size=700x412
2026-12-02 08:18:03 UTC  CROP  P10 P10_c01.jpg scan_box=1329,598,1541,662 size=700x211
2026-12-02 08:18:03 UTC  CROP  P11 P11_c01.jpg scan_box=1443,661,1674,706 size=700x136
2026-12-02 08:18:03 UTC  CROP  P12 P12_c01.jpg scan_box=664,699,763,764 size=700x460
2026-12-02 08:18:03 UTC  CROP  P13 P13_c01.jpg scan_box=451,809,742,870 size=700x147
2026-12-02 08:18:04 UTC  CROP  P16 P16_c01.jpg scan_box=172,916,405,972 size=700x168
2026-12-02 08:18:04 UTC  CROP  P19 P19_c01.jpg scan_box=1559,1086,1637,1142 size=700x503
2026-12-02 08:18:04 UTC  CROP  P25 P25_c01.jpg scan_box=1491,1469,1662,1525 size=700x229
2026-12-02 08:18:04 UTC  CROP  P26 P26_c01.jpg scan_box=1578,1524,1647,1581 size=700x578
2026-12-02 08:18:04 UTC  CROP  P28 P28_c01.jpg scan_box=1153,1636,1250,1688 size=700x375
2026-12-02 08:18:04 UTC  CROP  P30 P30_c01.jpg scan_box=1484,1638,1653,1690 size=700x215
2026-12-02 08:18:05 UTC  CROP  P36 P36_c01.jpg scan_box=1481,1896,1600,1958 size=700x365
2026-12-02 08:18:05 UTC  CROP  P39 P39_c01.jpg scan_box=675,2181,762,2230 size=700x394
2026-12-02 08:18:49 UTC  READINGS  places=29 letters=58 seen_sha256=592b815a674b2f596a328419c71d05e939ec833659c362a87862ea913fe0ec3f
2026-12-02 08:20:13 UTC  CROP  P38 P38_c01.jpg scan_box=1316,2128,1578,2181 size=700x142
2026-12-02 08:20:13 UTC  CROP  X01 X01_c01.jpg scan_box=399,1238,573,1290 size=700x209 on=G05
2026-12-02 08:22:58 UTC  APPLY  places=29 changed=8 page_sha256=0d3bc1d87286093f9bd01344c6d5fef8b59722bb40e4cac047c5db6c29405ac6 answers_sha256=7223ec3e05627352924743d257e37b4720d59fdbe414821d331fa0f08d3944b8 unknown_commands=0
2026-12-02 08:22:58 UTC  DONE  all conditions hold
2026-12-02 08:53:27 UTC  DONE  all conditions hold
```
