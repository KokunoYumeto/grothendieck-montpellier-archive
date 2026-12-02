# How the run worked: Q76_02_76_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_02_76_008

Page: cote 76, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:26:28 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=34
2026-12-02 11:27:39 UTC  CROP  P02 P02_c01.jpg scan_box=1175,144,1516,307 size=700x335 on=page.jpg
2026-12-02 11:27:39 UTC  CROP  P04 P04_c01.jpg scan_box=513,267,679,362 size=700x401
2026-12-02 11:27:39 UTC  CROP  P05 P05_c01.jpg scan_box=231,368,360,454 size=700x467
2026-12-02 11:27:39 UTC  CROP  P07 P07_c01.jpg scan_box=723,474,1046,573 size=700x215
2026-12-02 11:27:40 UTC  CROP  P08 P08_c01.jpg scan_box=272,680,506,774 size=700x281
2026-12-02 11:27:40 UTC  CROP  P12 P12_c01.jpg scan_box=1023,1371,1304,1473 size=700x254
2026-12-02 11:27:40 UTC  CROP  P14 P14_c01.jpg scan_box=408,1451,578,1538 size=700x358
2026-12-02 11:27:40 UTC  CROP  P16 P16_c01.jpg scan_box=1079,1459,1250,1539 size=700x327
2026-12-02 11:27:40 UTC  CROP  P20 P20_c01.jpg scan_box=700,1598,918,1667 size=700x222
2026-12-02 11:27:40 UTC  CROP  P21 P21_c01.jpg scan_box=1130,1593,1385,1676 size=700x228
2026-12-02 11:27:41 UTC  CROP  P22 P22_c01.jpg scan_box=811,1741,1329,1831 size=700x122
2026-12-02 11:27:41 UTC  CROP  P24 P24_c01.jpg scan_box=408,1809,751,1873 size=700x131
2026-12-02 11:27:41 UTC  CROP  P25 P25_c01.jpg scan_box=836,1831,964,1915 size=700x459
2026-12-02 11:27:41 UTC  CROP  P27 P27_c01.jpg scan_box=1159,1811,1487,1930 size=700x254
2026-12-02 11:27:41 UTC  CROP  P29 P29_c01.jpg scan_box=527,1891,662,1966 size=700x389
2026-12-02 11:27:41 UTC  CROP  P30 P30_c01.jpg scan_box=789,1892,997,1970 size=700x262
2026-12-02 11:27:42 UTC  CROP  P34 P34_c01.jpg scan_box=1090,2132,1425,2212 size=700x167
2026-12-02 11:28:58 UTC  READINGS  places=17 letters=33 seen_sha256=b91f8bbe8db86b40ce740480a827dafe174f691a0b067705bb0bcf96d0135418
2026-12-02 11:30:15 UTC  CROP  P24 P24_c02.jpg scan_box=226,1841,489,1941 size=700x266
2026-12-02 11:32:16 UTC  APPLY  places=17 changed=5 page_sha256=e048bfdbdf547c2fef8f64a6f15b91b648f4635e48779cf44f8d636cc3b646b8 answers_sha256=86870fe47cce7e2d9ac75e37dd808ff9a75cb889b8616d04c3eb3c72d168b9d1 unknown_commands=0
2026-12-02 11:32:16 UTC  DONE  all conditions hold
2026-12-02 12:02:33 UTC  DONE  all conditions hold
```
