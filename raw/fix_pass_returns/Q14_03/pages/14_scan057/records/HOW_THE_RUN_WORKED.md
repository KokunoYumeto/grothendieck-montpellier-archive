# How the run worked: Q14_03_14_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_03_14_057

Page: cote 14, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 13:39:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:08:35 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=18
2026-12-02 13:09:28 UTC  CROP  P01 P01_c01.jpg scan_box=236,65,447,147 size=700x272
2026-12-02 13:09:29 UTC  CROP  P02 P02_c01.jpg scan_box=492,190,643,296 size=700x491
2026-12-02 13:09:29 UTC  CROP  P03 P03_c01.jpg scan_box=679,188,837,288 size=700x443
2026-12-02 13:09:29 UTC  CROP  P05 P05_c01.jpg scan_box=1136,522,1231,597 size=700x553
2026-12-02 13:09:29 UTC  CROP  P06 P06_c01.jpg scan_box=744,898,855,962 size=700x404
2026-12-02 13:09:29 UTC  CROP  P08 P08_c01.jpg scan_box=1210,987,1313,1056 size=700x469
2026-12-02 13:09:30 UTC  CROP  P09 P09_c01.jpg scan_box=249,1482,509,1586 size=700x280
2026-12-02 13:09:30 UTC  CROP  P10 P10_c01.jpg scan_box=469,1483,573,1576 size=700x626
2026-12-02 13:09:30 UTC  CROP  P12 P12_c01.jpg scan_box=716,1583,921,1681 size=700x335
2026-12-02 13:09:30 UTC  CROP  P13 P13_c01.jpg scan_box=728,1658,850,1751 size=700x534
2026-12-02 13:09:30 UTC  CROP  P14 P14_c01.jpg scan_box=1048,1772,1122,1833 size=700x577
2026-12-02 13:10:19 UTC  READINGS  places=11 letters=21 seen_sha256=09d208b82b7c89e84c792c02e025fe7cad59d2f0de40f79e0ad7bdb28806578f
2026-12-02 13:11:40 UTC  APPLY  places=11 changed=6 page_sha256=63fe388e05422e3f2cd44276c0d62b9d9ca75773109d7d99cce10017b8d0472d answers_sha256=7e94a5fc696b3af74c9fcffdc19e8c22052a03e26c1fad77643162dbad3be555 unknown_commands=0
2026-12-02 13:11:40 UTC  DONE  all conditions hold
2026-12-02 13:37:39 UTC  APPLY  places=11 changed=6 page_sha256=63fe388e05422e3f2cd44276c0d62b9d9ca75773109d7d99cce10017b8d0472d answers_sha256=af5d6d7751922ea2295b0534e4063508b7e935b3a1e81053757cfc921fc3b1cc unknown_commands=0
2026-12-02 13:37:39 UTC  DONE  all conditions hold
2026-12-02 13:39:15 UTC  DONE  all conditions hold
```
