# How the run worked: Q34_02_34_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_02_34_161

Page: cote 34, scan 161. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:36:16 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=16
2026-12-02 08:37:06 UTC  CROP  P01 P01_c01.jpg scan_box=291,126,521,211 size=700x259
2026-12-02 08:37:06 UTC  CROP  P02 P02_c01.jpg scan_box=552,123,1035,205 size=700x119
2026-12-02 08:37:07 UTC  CROP  P02 P02_c02.jpg scan_box=726,209,973,289 size=700x227
2026-12-02 08:37:07 UTC  CROP  P03 P03_c01.jpg scan_box=574,357,880,431 size=700x169
2026-12-02 08:37:07 UTC  CROP  P04 P04_c01.jpg scan_box=305,449,836,545 size=700x127
2026-12-02 08:37:07 UTC  CROP  P05 P05_c01.jpg scan_box=1366,467,1587,529 size=700x196
2026-12-02 08:37:08 UTC  CROP  P06 P06_c01.jpg scan_box=544,573,903,651 size=700x152
2026-12-02 08:37:08 UTC  CROP  P07 P07_c01.jpg scan_box=679,631,1014,711 size=700x167
2026-12-02 08:37:08 UTC  CROP  P07 P07_c02.jpg scan_box=1029,623,1322,698 size=700x179
2026-12-02 08:37:08 UTC  CROP  P08 P08_c01.jpg scan_box=625,721,1074,789 size=700x106
2026-12-02 08:37:08 UTC  CROP  P09 P09_c01.jpg scan_box=542,850,935,930 size=700x142
2026-12-02 08:37:09 UTC  CROP  P09 P09_c02.jpg scan_box=1066,827,1426,904 size=700x150
2026-12-02 08:37:09 UTC  CROP  P10 P10_c01.jpg scan_box=688,1036,887,1106 size=700x246
2026-12-02 08:37:09 UTC  CROP  P12 P12_c01.jpg scan_box=468,1268,828,1372 size=700x202
2026-12-02 08:37:09 UTC  CROP  P12 P12_c02.jpg scan_box=968,1239,1577,1349 size=700x126
2026-12-02 08:37:10 UTC  CROP  P14 P14_c01.jpg scan_box=354,1487,767,1584 size=700x164
2026-12-02 08:37:10 UTC  CROP  P15 P15_c01.jpg scan_box=621,1535,1037,1644 size=700x183
2026-12-02 08:37:10 UTC  CROP  P15 P15_c02.jpg scan_box=1051,1519,1646,1649 size=700x153
2026-12-02 08:37:10 UTC  CROP  P16 P16_c01.jpg scan_box=294,1761,348,1845 size=450x700
2026-12-02 08:38:05 UTC  READINGS  places=14 letters=27 seen_sha256=0d76e064133725a16cd765a1624684b952b3b274afc29ffae1d3b4a63f39abf5
2026-12-02 08:41:27 UTC  APPLY  places=14 changed=12 page_sha256=d802daa7bb28cb47e8619fc3bb1112f5ff4d946e846c7b3a54541d94827e26f7 answers_sha256=e2e67ec3c9c55a395b893426ddc5b0a6daa103c28efa47c0eb94590935a2479f unknown_commands=0
2026-12-02 08:41:27 UTC  DONE  all conditions hold
2026-12-02 09:01:39 UTC  DONE  all conditions hold
2026-12-02 09:02:43 UTC  DONE  all conditions hold
```
