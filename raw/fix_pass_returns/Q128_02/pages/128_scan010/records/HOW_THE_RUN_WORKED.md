# How the run worked: Q128_02_128_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_02_128_010

Page: cote 128, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:49:13 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=16
2026-12-02 12:50:23 UTC  CROP  P05 P05_c01.jpg scan_box=295,806,648,944 size=700x274
2026-12-02 12:50:24 UTC  CROP  P06 P06_c01.jpg scan_box=345,1033,574,1123 size=700x275
2026-12-02 12:50:24 UTC  CROP  P07 P07_c01.jpg scan_box=708,1281,989,1471 size=700x473
2026-12-02 12:50:24 UTC  CROP  P07 P07_c02.jpg scan_box=995,1255,1281,1388 size=700x326
2026-12-02 12:50:24 UTC  CROP  P07 P07_c03.jpg scan_box=912,1456,1433,1535 size=700x106
2026-12-02 12:50:25 UTC  CROP  P08 P08_c01.jpg scan_box=715,1548,1187,1649 size=700x150
2026-12-02 12:50:25 UTC  CROP  P10 P10_c01.jpg scan_box=936,1640,1377,1717 size=700x122
2026-12-02 12:50:25 UTC  CROP  P11 P11_c01.jpg scan_box=947,1704,1120,1807 size=700x417
2026-12-02 12:50:25 UTC  CROP  P11 P11_c02.jpg scan_box=1229,1684,1489,1796 size=700x302
2026-12-02 12:50:26 UTC  CROP  P12 P12_c01.jpg scan_box=576,1793,888,1855 size=700x139
2026-12-02 12:50:26 UTC  CROP  P13 P13_c01.jpg scan_box=893,1841,1000,1889 size=700x314
2026-12-02 12:50:26 UTC  CROP  P15 P15_c01.jpg scan_box=698,1915,1142,2036 size=700x191
2026-12-02 12:50:26 UTC  CROP  P16 P16_c01.jpg scan_box=787,2029,1343,2133 size=700x131
2026-12-02 12:51:44 UTC  READINGS  places=11 letters=22 seen_sha256=18cf5d19f0b667b5145ce4288aa7fecff62ff221e63962f1867d40ad2ad87bfb
2026-12-02 12:54:11 UTC  CROP  P05 P05_c02.jpg scan_box=694,818,1111,915 size=700x163
2026-12-02 12:55:35 UTC  APPLY  places=11 changed=6 page_sha256=ddbcaeb4f34beec13825a43e383204566b3949994ed2e559f54e3066c96721a1 answers_sha256=0f1217aa39d7d10622928383b4f74e767de0c118fd264def000f5b2fafbd24f2 unknown_commands=0
2026-12-02 12:55:35 UTC  DONE  all conditions hold
2026-12-02 13:07:00 UTC  APPLY  places=11 changed=6 page_sha256=930ce56fa9646477498716eb18acb563abc5f71bb6c540aef5be6141c5a17821 answers_sha256=27a62554232d3290f710b07e215a2bd2283f2d0dbecb9969b6bdd050239063f8 unknown_commands=0
2026-12-02 13:07:00 UTC  DONE  all conditions hold
2026-12-02 13:14:56 UTC  DONE  all conditions hold
```
