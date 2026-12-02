# How the run worked: Q64_08_64_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_08_64_111

Page: cote 64, scan 111. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:27:27 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=12
2026-12-02 13:28:49 UTC  CROP  P01 P01_c01.jpg scan_box=497,81,594,246 size=412x700
2026-12-02 13:28:49 UTC  CROP  P03 P03_c01.jpg scan_box=700,319,796,428 size=617x700
2026-12-02 13:28:49 UTC  CROP  P03 P03_c02.jpg scan_box=1241,415,1423,507 size=700x354
2026-12-02 13:28:49 UTC  CROP  P04 P04_c01.jpg scan_box=436,786,603,1063 size=422x700
2026-12-02 13:28:49 UTC  CROP  P04 P04_c02.jpg scan_box=250,854,359,950 size=700x617
2026-12-02 13:28:50 UTC  CROP  P07 P07_c01.jpg scan_box=1283,1624,1659,1740 size=700x216
2026-12-02 13:28:50 UTC  CROP  P08 P08_c01.jpg scan_box=166,1838,915,1977 size=700x130
2026-12-02 13:28:50 UTC  CROP  P09 P09_c01.jpg scan_box=1146,1852,1425,1929 size=700x193
2026-12-02 13:28:50 UTC  CROP  P10 P10_c01.jpg scan_box=1423,2026,1616,2114 size=700x319
2026-12-02 13:28:50 UTC  CROP  P11 P11_c01.jpg scan_box=938,2087,1087,2165 size=700x366
2026-12-02 13:28:51 UTC  CROP  P12 P12_c01.jpg scan_box=1090,2108,1174,2175 size=700x558
2026-12-02 13:30:30 UTC  READINGS  places=9 letters=18 seen_sha256=aa5571bda9858fcbef70c67fe78581df342c2d86569dfbfd6c52b3945419eafc
2026-12-02 13:33:25 UTC  APPLY  places=9 changed=2 page_sha256=87f6879627b3d87f394d017996228533eeef64c0c01837db2567e5ef94313632 answers_sha256=00c2d02b0f08bb83c62c4a066d85b175f9c5416d51b0ab84cfbd816ceb11b9ce unknown_commands=0
2026-12-02 13:33:25 UTC  DONE  all conditions hold
2026-12-02 13:36:53 UTC  APPLY  places=9 changed=2 page_sha256=87f6879627b3d87f394d017996228533eeef64c0c01837db2567e5ef94313632 answers_sha256=59f54439c52f6e15051f6a1e387845b08b2c18bc4cb4f199865fd87700ccd948 unknown_commands=0
2026-12-02 13:36:53 UTC  DONE  all conditions hold
2026-12-02 13:39:27 UTC  DONE  all conditions hold
2026-12-02 13:41:21 UTC  DONE  all conditions hold
```
