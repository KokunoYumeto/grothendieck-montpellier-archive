# How the run worked: Q67_01_67_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_01_67_006

Page: cote 67, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:44:27 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=6
2026-12-02 09:48:18 UTC  CROP  P01 P01_c01.jpg scan_box=175,295,699,671 size=700x502 on=page.jpg
2026-12-02 09:48:18 UTC  CROP  P02 P02_c01.jpg scan_box=1159,1006,1547,1147 size=700x254 on=G01
2026-12-02 09:48:18 UTC  CROP  P02 P02_c02.jpg scan_box=930,838,1127,1147 size=446x700 on=G01
2026-12-02 09:48:18 UTC  CROP  P03 P03_c01.jpg scan_box=604,1405,1009,1757 size=700x608 on=G02
2026-12-02 09:48:18 UTC  CROP  P05 P05_c01.jpg scan_box=915,1939,1484,2083 size=700x177 on=G03
2026-12-02 09:48:18 UTC  CROP  P05 P05_c02.jpg scan_box=896,1810,1454,1945 size=700x169 on=G03
2026-12-02 09:48:19 UTC  CROP  P06 P06_c01.jpg scan_box=359,2204,610,2330 size=700x351 on=G03
2026-12-02 09:48:19 UTC  CROP  P07 P07_c01.jpg scan_box=162,2082,602,2233 size=700x240 on=G03
2026-12-02 09:48:19 UTC  CROP  P08 P08_c01.jpg scan_box=1024,2088,1559,2339 size=700x328 on=G03
2026-12-02 09:48:19 UTC  CROP  P09 P09_c01.jpg scan_box=222,956,648,1495 size=553x700 on=G02
2026-12-02 09:48:19 UTC  CROP  P09 P09_c02.jpg scan_box=17,1400,276,1729 size=551x700 on=M01
2026-12-02 09:50:52 UTC  READINGS  places=8 letters=15 seen_sha256=0c06403f80502caf16fd6d401ebc6155d6bf43a89a33fd29c6df494e76b74449
2026-12-02 09:51:46 UTC  CROP  P06 P06_c02.jpg scan_box=215,2155,446,2255 size=700x303 on=G03
2026-12-02 09:51:46 UTC  CROP  P07 P07_c02.jpg scan_box=1054,2197,1540,2341 size=700x207 on=G03
2026-12-02 09:53:12 UTC  APPLY  places=8 changed=2 page_sha256=cc17c1517223d7a39f285b266aeafe700e9f96fdc7783e6ad3a7ac2567b3cc96 answers_sha256=7064c4cfc4e0c79468543af7c985314590cb2f35a23519c4f2d0f196fa03ddc5 unknown_commands=0
2026-12-02 09:53:12 UTC  DONE  all conditions hold
2026-12-02 10:07:15 UTC  DONE  all conditions hold
```
