# How the run worked: Q91_18_91_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_18_91_136

Page: cote 91, scan 136. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:31 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=16
2026-12-02 11:36:58 UTC  CROP  P01 P01_c01.jpg scan_box=229,232,325,287 size=700x401
2026-12-02 11:36:58 UTC  CROP  P01 P01_c02.jpg scan_box=821,243,959,305 size=700x314
2026-12-02 11:36:58 UTC  CROP  P01 P01_c03.jpg scan_box=1240,253,1320,310 size=700x499
2026-12-02 11:36:58 UTC  CROP  P02 P02_c01.jpg scan_box=1128,294,1674,399 size=700x135
2026-12-02 11:36:58 UTC  CROP  P03 P03_c01.jpg scan_box=759,596,1045,692 size=700x235
2026-12-02 11:36:58 UTC  CROP  P03 P03_c02.jpg scan_box=1128,622,1386,684 size=700x168
2026-12-02 11:36:59 UTC  CROP  P04 P04_c01.jpg scan_box=416,503,621,591 size=700x300
2026-12-02 11:36:59 UTC  CROP  P05 P05_c01.jpg scan_box=793,498,1096,613 size=700x266
2026-12-02 11:36:59 UTC  CROP  P06 P06_c01.jpg scan_box=1227,425,1654,531 size=700x174
2026-12-02 11:36:59 UTC  CROP  P07 P07_c01.jpg scan_box=595,631,855,766 size=700x363
2026-12-02 11:36:59 UTC  CROP  P07 P07_c02.jpg scan_box=882,632,955,692 size=700x575
2026-12-02 11:37:00 UTC  CROP  P08 P08_c01.jpg scan_box=229,789,849,898 size=700x123 on=page.jpg
2026-12-02 11:37:00 UTC  CROP  P09 P09_c01.jpg scan_box=665,878,1043,995 size=700x217
2026-12-02 11:37:00 UTC  CROP  P10 P10_c01.jpg scan_box=266,1016,948,1122 size=700x109
2026-12-02 11:37:00 UTC  CROP  P11 P11_c01.jpg scan_box=286,1191,492,1281 size=700x306
2026-12-02 11:37:00 UTC  CROP  P12 P12_c01.jpg scan_box=879,1148,1113,1256 size=700x323
2026-12-02 11:37:00 UTC  CROP  P13 P13_c01.jpg scan_box=1132,1141,1433,1243 size=700x237
2026-12-02 11:37:00 UTC  CROP  P15 P15_c01.jpg scan_box=308,1276,417,1343 size=700x430
2026-12-02 11:37:01 UTC  CROP  P16 P16_c01.jpg scan_box=1355,1322,1665,1415 size=700x210
2026-12-02 11:37:51 UTC  CROP  P03 P03_c03.jpg scan_box=674,391,1009,483 size=700x192
2026-12-02 11:37:51 UTC  CROP  P03 P03_c04.jpg scan_box=1006,410,1254,472 size=700x175
2026-12-02 11:37:51 UTC  CROP  P01 P01_c04.jpg scan_box=245,348,323,410 size=700x556
2026-12-02 11:37:51 UTC  CROP  P12 P12_c02.jpg scan_box=896,1149,996,1204 size=700x385
2026-12-02 11:38:39 UTC  READINGS  places=15 letters=30 seen_sha256=72d2cdce5fd40fb219c5c212e725e51f0c9deb3459a2af9480d6ee4163e75d29
2026-12-02 11:40:06 UTC  CROP  P09 P09_c02.jpg scan_box=1037,880,1113,953 size=700x672
2026-12-02 11:42:23 UTC  APPLY  places=15 changed=9 page_sha256=47ec547b59caedc0b90b4c3047cac7a4e08b46e87ba0861ef02755ba2220da37 answers_sha256=e9ee7e2070b61dc32f2db076e1a6f172f217c0e0f4df886062f247dd489fcac2 unknown_commands=0
2026-12-02 11:42:23 UTC  DONE  all conditions hold
2026-12-02 12:12:24 UTC  APPLY  places=15 changed=9 page_sha256=47ec547b59caedc0b90b4c3047cac7a4e08b46e87ba0861ef02755ba2220da37 answers_sha256=43bc07afac983519b59b48a2dd8e5450898408d26472f4a2a25079fddba92510 unknown_commands=0
2026-12-02 12:12:24 UTC  DONE  all conditions hold
2026-12-02 12:13:39 UTC  DONE  all conditions hold
```
