# How the run worked: P78_05_78_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_05_78_025

Page: cote 78, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 08:24:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:04:36 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=25
2026-12-02 08:07:36 UTC  CROP  P02 P02_c01.jpg scan_box=930,50,1241,143 size=700x209
2026-12-02 08:07:36 UTC  CROP  P04 P04_c01.jpg scan_box=764,268,911,357 size=700x424
2026-12-02 08:07:36 UTC  CROP  P05 P05_c01.jpg scan_box=210,416,489,499 size=700x208
2026-12-02 08:07:37 UTC  CROP  P06 P06_c01.jpg scan_box=642,437,1332,519 size=700x83
2026-12-02 08:07:37 UTC  CROP  P07 P07_c01.jpg scan_box=340,570,664,656 size=700x186
2026-12-02 08:07:37 UTC  CROP  P09 P09_c01.jpg scan_box=1174,759,1270,846 size=700x634
2026-12-02 08:07:37 UTC  CROP  P10 P10_c01.jpg scan_box=1497,774,1594,833 size=700x426
2026-12-02 08:07:37 UTC  CROP  P11 P11_c01.jpg scan_box=588,870,836,983 size=700x319
2026-12-02 08:07:37 UTC  CROP  P13 P13_c01.jpg scan_box=613,1009,866,1125 size=700x321
2026-12-02 08:07:37 UTC  CROP  P13 P13_c02.jpg scan_box=633,1104,804,1182 size=700x319
2026-12-02 08:07:38 UTC  CROP  P14 P14_c01.jpg scan_box=1083,1198,1357,1305 size=700x273
2026-12-02 08:07:38 UTC  CROP  P18 P18_c01.jpg scan_box=900,1568,1293,1664 size=700x171
2026-12-02 08:07:38 UTC  CROP  P19 P19_c01.jpg scan_box=936,1697,1067,1774 size=700x411
2026-12-02 08:07:38 UTC  CROP  P22 P22_c01.jpg scan_box=541,2030,746,2107 size=700x263
2026-12-02 08:07:38 UTC  CROP  P24 P24_c01.jpg scan_box=745,2185,914,2315 size=700x538
2026-12-02 08:07:38 UTC  CROP  P25 P25_c01.jpg scan_box=1117,2188,1351,2290 size=700x305
2026-12-02 08:07:38 UTC  CROP  P12 P12_c01.jpg scan_box=1184,880,1495,997 size=700x263
2026-12-02 08:09:01 UTC  READINGS  places=15 letters=30 seen_sha256=03525fd2e2fdf486ff12ad9c663f89b0b3037c616521b52dbd330e3b0615c034
2026-12-02 08:10:21 UTC  CROP  P05 P05_c02.jpg scan_box=347,439,468,492 size=700x307
2026-12-02 08:11:30 UTC  APPLY  places=15 changed=2 page_sha256=fa57ceba5840c8525b0474fa7718e4f722a777354a83b5c794df3d2f9b625e68 answers_sha256=75f8f5aec536984556bae590920c27c1431796b29966df0b0926e9eefa0ed6da unknown_commands=0
2026-12-02 08:11:30 UTC  DONE  all conditions hold
2026-12-02 08:24:18 UTC  DONE  all conditions hold
```
