# How the run worked: P78_13_78_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_13_78_068

Page: cote 78, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:13:50 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=16
2026-12-02 08:16:01 UTC  CROP  P01 P01_c01.jpg scan_box=504,49,678,131 size=700x330
2026-12-02 08:16:02 UTC  CROP  P02 P02_c01.jpg scan_box=278,258,500,311 size=700x167
2026-12-02 08:16:02 UTC  CROP  P04 P04_c01.jpg scan_box=1147,471,1285,590 size=700x604
2026-12-02 08:16:02 UTC  CROP  P04 P04_c02.jpg scan_box=1439,463,1589,589 size=700x588
2026-12-02 08:16:02 UTC  CROP  P05 P05_c01.jpg scan_box=603,885,1056,990 size=700x162
2026-12-02 08:16:02 UTC  CROP  P06 P06_c01.jpg scan_box=424,1090,689,1189 size=700x262
2026-12-02 08:16:02 UTC  CROP  P07 P07_c01.jpg scan_box=1101,1026,1533,1163 size=700x222
2026-12-02 08:16:03 UTC  CROP  P08 P08_c01.jpg scan_box=1123,1321,1361,1406 size=700x250
2026-12-02 08:16:03 UTC  CROP  P09 P09_c01.jpg scan_box=992,1434,1536,1599 size=700x212
2026-12-02 08:16:03 UTC  CROP  P10 P10_c01.jpg scan_box=813,1648,1163,1790 size=700x284
2026-12-02 08:16:03 UTC  CROP  P11 P11_c01.jpg scan_box=650,1781,948,1874 size=700x218
2026-12-02 08:16:03 UTC  CROP  P12 P12_c01.jpg scan_box=448,1886,528,1975 size=629x700
2026-12-02 08:16:04 UTC  CROP  P13 P13_c01.jpg scan_box=843,1856,1277,1954 size=700x158
2026-12-02 08:16:04 UTC  CROP  P14 P14_c01.jpg scan_box=973,1929,1379,2025 size=700x166
2026-12-02 08:16:04 UTC  CROP  P15 P15_c01.jpg scan_box=1212,2102,1297,2187 size=700x700
2026-12-02 08:16:04 UTC  CROP  P17 P17_c01.jpg scan_box=19,1156,446,1567 size=700x674 on=page.jpg
2026-12-02 08:16:04 UTC  CROP  P17 P17_c02.jpg scan_box=15,1455,343,1855 size=574x700 on=page.jpg
2026-12-02 08:19:06 UTC  READINGS  places=15 letters=30 seen_sha256=b7c8fe6ce8430999be6a62521d9f0601e0c38a65e8119e1dcf0125d696cb89b5
2026-12-02 08:27:03 UTC  APPLY  places=15 changed=4 page_sha256=765c341774fcdf87c5436035e17e5ce9f702f6494dde95b05385ee688575f013 answers_sha256=cd7f75416f0296c37b32c311336b3697e38328abfad13fddc4bce603194898e9 unknown_commands=0
2026-12-02 08:27:03 UTC  DONE  all conditions hold
2026-12-02 08:29:46 UTC  APPLY  places=15 changed=4 page_sha256=765c341774fcdf87c5436035e17e5ce9f702f6494dde95b05385ee688575f013 answers_sha256=3ae41b1e793ff8dde56c3e5c02b7063845d6baac06acccb1d3a473a82af60a0c unknown_commands=0
2026-12-02 08:29:46 UTC  DONE  all conditions hold
2026-12-02 08:32:09 UTC  DONE  all conditions hold
```
