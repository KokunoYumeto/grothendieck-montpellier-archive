# How the run worked: Q119_15_119_152

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_15_119_152

Page: cote 119, scan 152. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:36:31 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-02 19:37:42 UTC  CROP  P01 P01_c01.jpg scan_box=723,72,1170,192 size=700x188
2026-12-02 19:37:43 UTC  CROP  P02 P02_c01.jpg scan_box=476,589,807,733 size=700x305
2026-12-02 19:37:43 UTC  CROP  P02 P02_c02.jpg scan_box=93,738,509,914 size=700x296
2026-12-02 19:37:44 UTC  CROP  P02 P02_c03.jpg scan_box=946,661,1214,757 size=700x251
2026-12-02 19:37:45 UTC  CROP  P02 P02_c04.jpg scan_box=562,774,663,907 size=532x700
2026-12-02 19:37:45 UTC  CROP  P04 P04_c01.jpg scan_box=635,1117,853,1204 size=700x279
2026-12-02 19:37:46 UTC  CROP  P05 P05_c01.jpg scan_box=857,1080,1555,1209 size=700x129
2026-12-02 19:37:46 UTC  CROP  P07 P07_c01.jpg scan_box=718,1359,907,1430 size=700x263
2026-12-02 19:37:47 UTC  CROP  P08 P08_c01.jpg scan_box=1302,1536,1552,1678 size=700x398
2026-12-02 19:37:48 UTC  CROP  P11 P11_c01.jpg scan_box=1365,1882,1671,1965 size=700x190
2026-12-02 19:37:49 UTC  CROP  P12 P12_c01.jpg scan_box=936,2071,1073,2146 size=700x383
2026-12-02 19:37:49 UTC  CROP  P15 P15_c01.jpg scan_box=1232,2158,1664,2260 size=700x165
2026-12-02 19:37:50 UTC  CROP  P16 P16_c01.jpg scan_box=683,2236,983,2315 size=700x184
2026-12-02 19:37:51 UTC  CROP  P18 P18_c01.jpg scan_box=1054,2246,1206,2313 size=700x309
2026-12-02 19:37:52 UTC  CROP  P19 P19_c01.jpg scan_box=72,1575,235,1754 size=637x700
2026-12-02 19:39:21 UTC  READINGS  places=13 letters=26 seen_sha256=3c5884f9aef03fa12f276bb82070deed93ee8f8e13c625c8ca0f3eb2da910125
2026-12-02 19:40:24 UTC  CROP  P15 P15_c02.jpg scan_box=1462,2163,1652,2260 size=700x357
2026-12-02 19:40:25 UTC  CROP  P02 P02_c05.jpg scan_box=1198,1810,1305,1898 size=700x576 on=G04
2026-12-02 19:43:12 UTC  APPLY  places=13 changed=8 page_sha256=d0646b6c2614490e2ee5f4046684afaf6c75ef854542796f7978260636c0ef2d answers_sha256=89061b699e3e569be052b4ec682e6067a3902f88edaa29fa1f2dd4ad74615a58 unknown_commands=0
2026-12-02 19:43:12 UTC  DONE  all conditions hold
```
