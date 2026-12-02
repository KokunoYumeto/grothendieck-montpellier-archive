# How the run worked: Q83_02_83_213

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_02_83_213

Page: cote 83, scan 213. Written by tools/done.py from out/progress.log, 2026-12-02 13:50:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:29:42 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=10
2026-12-02 13:31:02 UTC  CROP  P02 P02_c01.jpg scan_box=798,187,1099,499 size=675x700 on=page.jpg
2026-12-02 13:31:02 UTC  CROP  P03 P03_c01.jpg scan_box=347,614,631,966 size=565x700 on=page.jpg
2026-12-02 13:31:02 UTC  CROP  P04 P04_c01.jpg scan_box=491,570,615,695 size=694x700 on=page.jpg
2026-12-02 13:31:02 UTC  CROP  P06 P06_c01.jpg scan_box=347,219,651,479 size=700x599 on=page.jpg
2026-12-02 13:31:02 UTC  CROP  P08 P08_c01.jpg scan_box=675,355,1007,519 size=700x346 on=page.jpg
2026-12-02 13:31:03 UTC  CROP  P09 P09_c01.jpg scan_box=639,586,827,695 size=700x406 on=page.jpg
2026-12-02 13:31:03 UTC  CROP  P11 P11_c01.jpg scan_box=459,431,663,607 size=700x604 on=page.jpg
2026-12-02 13:31:03 UTC  CROP  P13 P13_c01.jpg scan_box=655,183,847,331 size=700x540 on=page.jpg
2026-12-02 13:31:03 UTC  CROP  P15 P15_c01.jpg scan_box=771,495,947,659 size=700x652 on=page.jpg
2026-12-02 13:31:03 UTC  CROP  P16 P16_c01.jpg scan_box=515,778,715,902 size=700x434 on=page.jpg
2026-12-02 13:31:03 UTC  CROP  P18 P18_c01.jpg scan_box=1223,539,1611,662 size=700x222
2026-12-02 13:31:03 UTC  CROP  P20 P20_c01.jpg scan_box=1700,882,2100,951 size=700x121
2026-12-02 13:31:04 UTC  CROP  P22 P22_c01.jpg scan_box=936,1227,1268,1344 size=700x247
2026-12-02 13:31:04 UTC  CROP  P22 P22_c02.jpg scan_box=1537,1165,1770,1327 size=700x487
2026-12-02 13:31:04 UTC  CROP  P23 P23_c01.jpg scan_box=1045,1352,1278,1452 size=700x300
2026-12-02 13:31:04 UTC  CROP  P24 P24_c01.jpg scan_box=1128,1531,1241,1596 size=700x403 on=G04
2026-12-02 13:31:04 UTC  CROP  P24 P24_c02.jpg scan_box=1121,1585,1273,1654 size=700x318 on=G04
2026-12-02 13:31:04 UTC  CROP  P25 P25_c01.jpg scan_box=1704,1434,1914,1527 size=700x310
2026-12-02 13:31:05 UTC  CROP  P26 P26_c01.jpg scan_box=2073,1393,2311,1540 size=700x432
2026-12-02 13:31:05 UTC  CROP  P27 P27_c01.jpg scan_box=1702,1555,1860,1631 size=700x337
2026-12-02 13:32:24 UTC  CROP  P09 P09_c02.jpg scan_box=939,715,1023,790 size=700x625 on=G01
2026-12-02 13:32:24 UTC  CROP  P26 P26_c02.jpg scan_box=2204,1451,2258,1500 size=700x635
2026-12-02 13:32:24 UTC  CROP  P23 P23_c02.jpg scan_box=1042,1421,1366,1516 size=700x205 on=G04
2026-12-02 13:33:17 UTC  READINGS  places=18 letters=36 seen_sha256=1f6d7bdc214afb2a8b95456561e55d810c540984393dccde7f19b9419632f327
2026-12-02 13:36:01 UTC  APPLY  places=18 changed=6 page_sha256=c016504ac8c53f930831c7ba0be4e4a3a6ee16fa7af1c69a453964fc2d555243 answers_sha256=c384af6f8b8814c29ea52543abea700680fe4e2eba79092c8ebb46b69e337111 unknown_commands=0
2026-12-02 13:36:01 UTC  DONE  all conditions hold
2026-12-02 13:50:46 UTC  DONE  all conditions hold
```
