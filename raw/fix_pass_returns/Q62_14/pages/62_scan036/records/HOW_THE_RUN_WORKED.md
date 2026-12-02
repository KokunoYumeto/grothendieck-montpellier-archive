# How the run worked: Q62_14_62_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_14_62_036

Page: cote 62, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 13:22:08 UTC.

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
| a letter | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:07 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=13
2026-12-02 12:52:26 UTC  CROP  P01 P01_c01.jpg scan_box=435,16,827,154 size=700x246
2026-12-02 12:52:26 UTC  CROP  P01 P01_c02.jpg scan_box=909,75,1215,145 size=700x160
2026-12-02 12:52:27 UTC  CROP  P02 P02_c01.jpg scan_box=467,835,580,886 size=700x316
2026-12-02 12:52:27 UTC  CROP  P03 P03_c01.jpg scan_box=1135,746,1669,873 size=700x166 on=page.jpg
2026-12-02 12:52:27 UTC  CROP  P04 P04_c01.jpg scan_box=652,1140,773,1225 size=700x492
2026-12-02 12:52:27 UTC  CROP  P06 P06_c01.jpg scan_box=301,1221,492,1286 size=700x238
2026-12-02 12:52:28 UTC  CROP  P08 P08_c01.jpg scan_box=1147,1302,1446,1385 size=700x194
2026-12-02 12:52:28 UTC  CROP  P10 P10_c01.jpg scan_box=1314,1476,1563,1570 size=700x264
2026-12-02 12:52:28 UTC  CROP  P11 P11_c01.jpg scan_box=1209,1571,1665,1667 size=700x147
2026-12-02 12:52:28 UTC  CROP  P11 P11_c02.jpg scan_box=1307,1667,1519,1746 size=700x261 on=G04
2026-12-02 12:52:29 UTC  CROP  P13 P13_c01.jpg scan_box=1175,1868,1262,1962 size=648x700
2026-12-02 12:53:29 UTC  READINGS  places=9 letters=18 seen_sha256=758732bbfab258d36316e1d2b7b0a3db125a3484ea667b3f55ed5d5f1967f2ee
2026-12-02 12:55:48 UTC  APPLY  places=9 changed=2 page_sha256=60bc96405f8e1e0069d735ce78875e94c5d54de7f849d7b4846d16fd38a62998 answers_sha256=f736c0f14599b0d716905749d7687c935c6c0c2340374fee2918acefa570ea2e unknown_commands=0
2026-12-02 12:55:48 UTC  DONE  all conditions hold
2026-12-02 13:22:08 UTC  DONE  all conditions hold
```
