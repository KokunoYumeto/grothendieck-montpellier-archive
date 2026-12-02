# How the run worked: Q91_09_91_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_09_91_063

Page: cote 91, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:07 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=14
2026-12-02 12:42:21 UTC  CROP  P01 P01_c01.jpg scan_box=484,106,623,157 size=700x257
2026-12-02 12:42:21 UTC  CROP  P02 P02_c01.jpg scan_box=1118,171,1291,231 size=700x243
2026-12-02 12:42:22 UTC  CROP  P03 P03_c01.jpg scan_box=1441,365,1562,431 size=700x382
2026-12-02 12:42:22 UTC  CROP  P04 P04_c01.jpg scan_box=1061,555,1271,618 size=700x210
2026-12-02 12:42:22 UTC  CROP  P05 P05_c01.jpg scan_box=1115,733,1289,804 size=700x286
2026-12-02 12:42:22 UTC  CROP  P07 P07_c01.jpg scan_box=330,1097,598,1145 size=700x125
2026-12-02 12:42:23 UTC  CROP  P08 P08_c01.jpg scan_box=814,1107,1130,1186 size=700x175
2026-12-02 12:42:23 UTC  CROP  P09 P09_c01.jpg scan_box=834,1195,957,1243 size=700x273
2026-12-02 12:42:23 UTC  CROP  P10 P10_c01.jpg scan_box=602,1593,941,1660 size=700x138
2026-12-02 12:42:23 UTC  CROP  P11 P11_c01.jpg scan_box=670,1724,815,1785 size=700x294
2026-12-02 12:42:24 UTC  CROP  P12 P12_c01.jpg scan_box=1206,1671,1615,1798 size=700x217
2026-12-02 12:42:24 UTC  CROP  P14 P14_c01.jpg scan_box=376,2122,478,2176 size=700x371
2026-12-02 12:42:24 UTC  CROP  P15 P15_c01.jpg scan_box=1398,2116,1503,2178 size=700x413
2026-12-02 12:42:24 UTC  CROP  X01 X01_c01.jpg scan_box=1023,938,1493,1055 size=700x174 on=G03
2026-12-02 12:42:24 UTC  CROP  X02 X02_c01.jpg scan_box=1099,2148,1321,2216 size=700x214 on=G05
2026-12-02 12:43:08 UTC  READINGS  places=13 letters=23 seen_sha256=b5e712d038395ee89c110d8bd1f6a066ed213063ecc3bada804fb947d59e13e5
2026-12-02 12:44:44 UTC  CROP  X02 X02_c02.jpg scan_box=834,1193,960,1249 size=700x311 on=G03
2026-12-02 12:45:48 UTC  APPLY  places=13 changed=8 page_sha256=86a5a6b3faec14ff1dc3aecda3c83a9a5a952fb2048ee167e9ab10145f888a88 answers_sha256=60d999d885096acb305dd48b723966d9539acf366ab0209a7c423d29abd59af2 unknown_commands=0
2026-12-02 12:45:48 UTC  DONE  all conditions hold
2026-12-02 13:12:55 UTC  DONE  all conditions hold
```
