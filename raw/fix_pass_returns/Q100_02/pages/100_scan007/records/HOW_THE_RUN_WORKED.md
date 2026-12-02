# How the run worked: Q100_02_100_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_02_100_007

Page: cote 100, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:47 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=30
2026-12-02 12:39:47 UTC  CROP  P02 P02_c01.jpg scan_box=243,157,549,223 size=700x151
2026-12-02 12:39:47 UTC  CROP  P05 P05_c01.jpg scan_box=611,272,1045,389 size=700x189
2026-12-02 12:39:48 UTC  CROP  P09 P09_c01.jpg scan_box=240,567,493,658 size=700x252
2026-12-02 12:39:48 UTC  CROP  P10 P10_c01.jpg scan_box=1126,543,1358,636 size=700x281
2026-12-02 12:39:48 UTC  CROP  P12 P12_c01.jpg scan_box=1366,592,1571,693 size=700x345
2026-12-02 12:39:49 UTC  CROP  P13 P13_c01.jpg scan_box=1587,568,1710,684 size=700x660
2026-12-02 12:39:49 UTC  CROP  P14 P14_c01.jpg scan_box=268,707,648,819 size=700x206
2026-12-02 12:39:50 UTC  CROP  P16 P16_c01.jpg scan_box=813,786,1024,873 size=700x289
2026-12-02 12:39:50 UTC  CROP  P22 P22_c01.jpg scan_box=487,1032,700,1131 size=700x325
2026-12-02 12:39:51 UTC  CROP  P23 P23_c01.jpg scan_box=212,1154,586,1254 size=700x187
2026-12-02 12:39:51 UTC  CROP  P25 P25_c01.jpg scan_box=1044,1192,1330,1293 size=700x247
2026-12-02 12:39:51 UTC  CROP  P26 P26_c01.jpg scan_box=221,1359,364,1436 size=700x377
2026-12-02 12:39:52 UTC  CROP  P27 P27_c01.jpg scan_box=857,1309,1010,1395 size=700x393
2026-12-02 12:39:52 UTC  CROP  P28 P28_c01.jpg scan_box=1360,1268,1616,1367 size=700x271
2026-12-02 12:39:52 UTC  CROP  P29 P29_c01.jpg scan_box=1379,1369,1650,1451 size=700x212
2026-12-02 12:39:53 UTC  CROP  P30 P30_c01.jpg scan_box=509,1965,884,2079 size=700x213
2026-12-02 12:39:53 UTC  CROP  P30 P30_c02.jpg scan_box=255,2107,651,2216 size=700x193
2026-12-02 12:39:53 UTC  CROP  P31 P31_c01.jpg scan_box=944,51,1420,153 size=700x150 on=G01
2026-12-02 12:39:53 UTC  CROP  P32 P32_c01.jpg scan_box=1231,323,1722,486 size=700x232 on=G01
2026-12-02 12:39:54 UTC  CROP  P33 P33_c01.jpg scan_box=837,49,941,117 size=700x458 on=G01
2026-12-02 12:41:51 UTC  READINGS  places=21 letters=39 seen_sha256=594023e8df4b4d2950638d1e8b0ae04b0558dabf6ea17a43986866954b5b7fa3
2026-12-02 12:42:35 UTC  CROP  P31 P31_c02.jpg scan_box=1389,84,1692,219 size=700x312 on=G01
2026-12-02 12:42:35 UTC  CROP  P32 P32_c02.jpg scan_box=1501,349,1727,479 size=700x403 on=G01
2026-12-02 12:42:35 UTC  CROP  X01 X01_c01.jpg scan_box=78,1627,169,1773 size=436x700 on=page.jpg
2026-12-02 12:46:28 UTC  APPLY  places=21 changed=11 page_sha256=2922c2fe2838b8fe70b576d1d6246a1ec37f0832514944a9a0d5efa2b58fcacf answers_sha256=6f24dd21406b875f2be5cb27cb2c287ec57a8913bfe92fba970a63776596c724 unknown_commands=0
2026-12-02 12:46:28 UTC  DONE  all conditions hold
2026-12-02 12:51:01 UTC  DONE  all conditions hold
```
