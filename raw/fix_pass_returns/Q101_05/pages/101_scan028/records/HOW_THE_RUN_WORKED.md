# How the run worked: Q101_05_101_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_05_101_028

Page: cote 101, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:30 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=22
2026-12-02 11:33:10 UTC  CROP  P02 P02_c01.jpg scan_box=338,320,428,389 size=700x537
2026-12-02 11:33:10 UTC  CROP  P03 P03_c01.jpg scan_box=1062,297,1170,431 size=564x700
2026-12-02 11:33:10 UTC  CROP  P03 P03_c02.jpg scan_box=343,394,900,480 size=700x108
2026-12-02 11:33:11 UTC  CROP  P04 P04_c01.jpg scan_box=1044,552,1483,670 size=700x188
2026-12-02 11:33:11 UTC  CROP  P05 P05_c01.jpg scan_box=1345,653,1623,760 size=700x269
2026-12-02 11:33:11 UTC  CROP  P06 P06_c01.jpg scan_box=950,774,1373,894 size=700x199
2026-12-02 11:33:11 UTC  CROP  P07 P07_c01.jpg scan_box=963,910,1418,993 size=700x128
2026-12-02 11:33:11 UTC  CROP  P08 P08_c01.jpg scan_box=358,991,835,1092 size=700x148
2026-12-02 11:33:12 UTC  CROP  P09 P09_c01.jpg scan_box=496,1102,612,1176 size=700x447
2026-12-02 11:33:12 UTC  CROP  P10 P10_c01.jpg scan_box=685,1084,986,1186 size=700x237
2026-12-02 11:33:12 UTC  CROP  P11 P11_c01.jpg scan_box=1216,1077,1445,1176 size=700x303
2026-12-02 11:33:12 UTC  CROP  P12 P12_c01.jpg scan_box=1249,1256,1358,1358 size=700x655
2026-12-02 11:33:12 UTC  CROP  P18 P18_c01.jpg scan_box=391,1962,557,2044 size=700x346
2026-12-02 11:33:13 UTC  CROP  P19 P19_c01.jpg scan_box=596,1960,716,2053 size=700x542
2026-12-02 11:33:13 UTC  CROP  P21 P21_c01.jpg scan_box=1600,2045,1716,2186 size=576x700
2026-12-02 11:33:13 UTC  CROP  P22 P22_c01.jpg scan_box=1267,2129,1712,2217 size=700x138
2026-12-02 11:34:32 UTC  READINGS  places=13 letters=25 seen_sha256=9c09ecc01fd8fba430dbf6a476a68a93c81a9b655458bed34a07c8c0dd88d559
2026-12-02 11:35:34 UTC  CROP  P22 P22_c02.jpg scan_box=1366,2134,1443,2203 size=700x627
2026-12-02 11:37:21 UTC  APPLY  places=13 changed=4 page_sha256=68fd71dca939d1ec962fb9de32bd1fc5a5b7d0a0fa69560b3c7c06dfb2d63cbb answers_sha256=6d74bc5b42916e584284f16549f46487af2f976ceb8b61caf95a23c745bf92b2 unknown_commands=0
2026-12-02 11:37:21 UTC  DONE  all conditions hold
2026-12-02 12:05:17 UTC  DONE  all conditions hold
```
