# How the run worked: Q23_02_23_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_02_23_026

Page: cote 23, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:48 UTC.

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
| a letter | 5 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:09 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=14
2026-12-02 12:33:01 UTC  CROP  P01 P01_c01.jpg scan_box=786,58,981,146 size=700x316
2026-12-02 12:33:01 UTC  CROP  P01 P01_c02.jpg scan_box=520,93,625,183 size=700x600
2026-12-02 12:33:01 UTC  CROP  P02 P02_c01.jpg scan_box=333,340,566,427 size=700x261
2026-12-02 12:33:01 UTC  CROP  P04 P04_c01.jpg scan_box=610,591,705,686 size=700x700 on=G02
2026-12-02 12:33:01 UTC  CROP  P05 P05_c01.jpg scan_box=404,715,952,824 size=700x139
2026-12-02 12:33:02 UTC  CROP  P05 P05_c02.jpg scan_box=1202,716,1536,826 size=700x231
2026-12-02 12:33:02 UTC  CROP  P06 P06_c01.jpg scan_box=706,931,1024,1023 size=700x203
2026-12-02 12:33:02 UTC  CROP  P07 P07_c01.jpg scan_box=360,1092,835,1193 size=700x149
2026-12-02 12:33:02 UTC  CROP  P08 P08_c01.jpg scan_box=644,1181,1065,1263 size=700x136
2026-12-02 12:33:02 UTC  CROP  P12 P12_c01.jpg scan_box=385,1692,474,1755 size=700x496 on=G04
2026-12-02 12:33:03 UTC  CROP  P13 P13_c01.jpg scan_box=487,1742,843,1856 size=700x224
2026-12-02 12:33:03 UTC  CROP  P13 P13_c02.jpg scan_box=735,1819,1194,1928 size=700x166
2026-12-02 12:33:03 UTC  CROP  P14 P14_c01.jpg scan_box=647,2061,878,2147 size=700x261
2026-12-02 12:33:03 UTC  CROP  P15 P15_c01.jpg scan_box=19,358,359,671 size=700x644
2026-12-02 12:33:03 UTC  CROP  P16 P16_c01.jpg scan_box=374,968,470,1080 size=600x700
2026-12-02 12:39:33 UTC  READINGS  places=13 letters=24 seen_sha256=be0e9027ab7d031d845322f0180468e5ee78ca8af7bc93c860a6c392f7521856
2026-12-02 12:40:35 UTC  CROP  P13 P13_c03.jpg scan_box=1249,1763,1496,1836 size=700x207
2026-12-02 12:40:36 UTC  CROP  X01 X01_c01.jpg scan_box=587,458,983,588 size=700x230 on=G01
2026-12-02 12:48:33 UTC  APPLY  places=13 changed=7 page_sha256=e968dec9b1ed5fcbb2ccbf44d9b646aa0fb5638434193b3acda0d447075098ae answers_sha256=56fc30a8318c285eeb7b8b7de63190dc0572a17e4fbeadccf036080cbe32b3c3 unknown_commands=0
2026-12-02 12:48:33 UTC  DONE  all conditions hold
2026-12-02 13:08:48 UTC  DONE  all conditions hold
```
