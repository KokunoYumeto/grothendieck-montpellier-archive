# How the run worked: Q80_06_80_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_06_80_039

Page: cote 80, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:46 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=17
2026-12-02 11:46:02 UTC  CROP  P02 P02_c01.jpg scan_box=747,230,1118,311 size=700x153
2026-12-02 11:46:02 UTC  CROP  P03 P03_c01.jpg scan_box=1390,238,1678,327 size=700x216
2026-12-02 11:46:02 UTC  CROP  P04 P04_c01.jpg scan_box=967,309,1183,391 size=700x266
2026-12-02 11:46:02 UTC  CROP  P05 P05_c01.jpg scan_box=1349,303,1582,389 size=700x258
2026-12-02 11:46:03 UTC  CROP  P07 P07_c01.jpg scan_box=974,624,1354,718 size=700x173
2026-12-02 11:46:03 UTC  CROP  P08 P08_c01.jpg scan_box=652,730,940,796 size=700x160
2026-12-02 11:46:03 UTC  CROP  P09 P09_c01.jpg scan_box=1269,818,1395,866 size=700x267
2026-12-02 11:46:03 UTC  CROP  P10 P10_c01.jpg scan_box=1283,856,1559,959 size=700x261
2026-12-02 11:46:03 UTC  CROP  P11 P11_c01.jpg scan_box=825,1214,974,1281 size=700x315
2026-12-02 11:46:04 UTC  CROP  P12 P12_c01.jpg scan_box=423,1307,811,1377 size=700x126
2026-12-02 11:46:04 UTC  CROP  P14 P14_c01.jpg scan_box=683,1587,960,1681 size=700x238
2026-12-02 11:46:04 UTC  CROP  P15 P15_c01.jpg scan_box=266,1681,472,1757 size=700x258
2026-12-02 11:46:04 UTC  CROP  P16 P16_c01.jpg scan_box=255,1860,494,1939 size=700x231
2026-12-02 11:46:05 UTC  CROP  P17 P17_c01.jpg scan_box=1031,2125,1257,2213 size=700x273
2026-12-02 11:46:05 UTC  CROP  P18 P18_c01.jpg scan_box=23,61,340,376 size=700x696 on=G01
2026-12-02 11:47:32 UTC  CROP  P02 P02_c02.jpg scan_box=453,226,669,297 size=700x230
2026-12-02 11:47:32 UTC  CROP  P18 P18_c02.jpg scan_box=23,304,113,377 size=700x568 on=G01
2026-12-02 11:48:11 UTC  READINGS  places=17 letters=34 seen_sha256=21498479b74f86332f4c5572c20c709069b318c8d169bbaabe2ef98c69c90c88
2026-12-02 11:50:30 UTC  CROP  P18 P18_c03.jpg scan_box=131,131,349,288 size=700x504 on=G01
2026-12-02 11:50:30 UTC  CROP  P01 P01_c01.jpg scan_box=1093,152,1417,240 size=700x190
2026-12-02 11:53:03 UTC  APPLY  places=17 changed=4 page_sha256=d6da57c16703aaab6312aafa3428f73d1eae76431d604530e7eafb5e10282763 answers_sha256=34d2fca662d2262fbe3013c810d7f616d74b20001db57a5e66de859c9857561d unknown_commands=0
2026-12-02 11:53:04 UTC  DONE  all conditions hold
2026-12-02 12:20:07 UTC  DONE  all conditions hold
```
