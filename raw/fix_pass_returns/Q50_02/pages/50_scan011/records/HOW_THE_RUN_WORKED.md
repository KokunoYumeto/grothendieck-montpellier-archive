# How the run worked: Q50_02_50_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q50_02_50_011

Page: cote 50, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 13:53:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:04:34 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=17
2026-12-02 13:16:24 UTC  CROP  P02 P02_c01.jpg scan_box=774,75,840,154 size=585x700
2026-12-02 13:16:24 UTC  CROP  P04 P04_c01.jpg scan_box=840,201,1020,285 size=700x327
2026-12-02 13:16:24 UTC  CROP  P05 P05_c01.jpg scan_box=709,408,906,491 size=700x295
2026-12-02 13:16:24 UTC  CROP  P05 P05_c02.jpg scan_box=1015,403,1139,470 size=700x378
2026-12-02 13:16:25 UTC  CROP  P06 P06_c01.jpg scan_box=336,701,376,747 size=609x700
2026-12-02 13:16:25 UTC  CROP  P07 P07_c01.jpg scan_box=774,679,976,759 size=700x277
2026-12-02 13:16:25 UTC  CROP  P07 P07_c02.jpg scan_box=1331,651,1447,762 size=700x670
2026-12-02 13:16:25 UTC  CROP  P08 P08_c01.jpg scan_box=1014,1044,1187,1087 size=700x174
2026-12-02 13:16:25 UTC  CROP  P09 P09_c01.jpg scan_box=1018,1163,1184,1230 size=700x283
2026-12-02 13:16:26 UTC  CROP  P10 P10_c01.jpg scan_box=1050,1226,1208,1294 size=700x301
2026-12-02 13:16:26 UTC  CROP  P11 P11_c01.jpg scan_box=842,1316,1118,1397 size=700x205
2026-12-02 13:16:26 UTC  CROP  P14 P14_c01.jpg scan_box=1090,1691,1374,1757 size=700x163
2026-12-02 13:16:26 UTC  CROP  P15 P15_c01.jpg scan_box=747,1775,1044,1951 size=700x415
2026-12-02 13:16:26 UTC  CROP  P15 P15_c02.jpg scan_box=1444,1786,1684,1959 size=700x505
2026-12-02 13:16:27 UTC  CROP  P16 P16_c01.jpg scan_box=879,1920,1148,1995 size=700x195
2026-12-02 13:16:27 UTC  CROP  P17 P17_c01.jpg scan_box=619,2019,831,2113 size=700x310
2026-12-02 13:16:27 UTC  CROP  P17 P17_c02.jpg scan_box=1452,2008,1677,2088 size=700x249
2026-12-02 13:16:27 UTC  CROP  P18 P18_c01.jpg scan_box=1300,46,1623,190 size=700x312 on=G01
2026-12-02 13:21:06 UTC  READINGS  places=16 letters=30 seen_sha256=e150d5cfc64de36a8f70e3d0cfaffb601d58fe7fdf3169f3aa94ddf79926667d
2026-12-02 13:25:12 UTC  CROP  P07 P07_c03.jpg scan_box=569,696,703,756 size=700x313 on=G02
2026-12-02 13:25:13 UTC  CROP  P08 P08_c02.jpg scan_box=858,1059,1021,1135 size=700x326 on=G03
2026-12-02 13:25:13 UTC  CROP  P15 P15_c03.jpg scan_box=1132,1861,1443,1961 size=700x225 on=G04
2026-12-02 13:25:13 UTC  CROP  X01 X01_c01.jpg scan_box=537,1691,890,1781 size=700x178 on=G04
2026-12-02 13:51:35 UTC  APPLY  places=16 changed=8 page_sha256=f9cb19c929a82619240f87ad8ee26765f28bf9d94a1c1942ae9860f13dfa8748 answers_sha256=2d17fc7be9b802cc389b0611007c1390e20e9a1dfeb1d1e044818607b0af589e unknown_commands=0
2026-12-02 13:51:35 UTC  DONE  all conditions hold
2026-12-02 13:53:17 UTC  DONE  all conditions hold
```
