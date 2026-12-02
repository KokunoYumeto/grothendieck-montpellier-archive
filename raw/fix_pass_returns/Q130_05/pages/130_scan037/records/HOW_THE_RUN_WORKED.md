# How the run worked: Q130_05_130_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_05_130_037

Page: cote 130, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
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
2026-12-02 12:35:31 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=23
2026-12-02 12:36:41 UTC  CROP  P02 P02_c01.jpg scan_box=1271,28,1552,148 size=700x299
2026-12-02 12:36:42 UTC  CROP  P04 P04_c01.jpg scan_box=432,302,592,395 size=700x407
2026-12-02 12:36:42 UTC  CROP  P05 P05_c01.jpg scan_box=1071,400,1304,496 size=700x288
2026-12-02 12:36:43 UTC  CROP  P06 P06_c01.jpg scan_box=509,536,612,616 size=700x544
2026-12-02 12:36:43 UTC  CROP  P07 P07_c01.jpg scan_box=692,588,801,662 size=700x475
2026-12-02 12:36:44 UTC  CROP  P09 P09_c01.jpg scan_box=1058,885,1184,979 size=700x522
2026-12-02 12:36:44 UTC  CROP  P10 P10_c01.jpg scan_box=1348,831,1625,940 size=700x275
2026-12-02 12:36:45 UTC  CROP  P12 P12_c01.jpg scan_box=1172,985,1627,1086 size=700x155
2026-12-02 12:36:46 UTC  CROP  P13 P13_c01.jpg scan_box=590,1166,719,1273 size=700x581
2026-12-02 12:36:46 UTC  CROP  P14 P14_c01.jpg scan_box=771,1274,904,1333 size=700x311
2026-12-02 12:36:46 UTC  CROP  P16 P16_c01.jpg scan_box=482,1325,765,1381 size=700x139
2026-12-02 12:36:47 UTC  CROP  P17 P17_c01.jpg scan_box=1420,1507,1609,1582 size=700x278
2026-12-02 12:36:47 UTC  CROP  P21 P21_c01.jpg scan_box=325,1858,797,2003 size=700x215
2026-12-02 12:36:48 UTC  CROP  P22 P22_c01.jpg scan_box=343,2000,483,2082 size=700x410
2026-12-02 12:36:49 UTC  CROP  P23 P23_c01.jpg scan_box=342,2079,773,2134 size=700x89
2026-12-02 12:38:44 UTC  READINGS  places=15 letters=27 seen_sha256=16e84ed60084d2d499743b11343eb9baac36c87eaf62ea378bd760a886489597
2026-12-02 12:40:17 UTC  CROP  P23 P23_c02.jpg scan_box=615,2090,699,2133 size=700x358
2026-12-02 12:40:19 UTC  CROP  X01 X01_c01.jpg scan_box=1258,1781,1449,1854 size=700x268 on=G04
2026-12-02 12:41:32 UTC  APPLY  places=15 changed=2 page_sha256=35125efb1d6c4c20377aebbb4c9c694ebd7a6aca0eab25c7cb54e8e62bae6501 answers_sha256=385450b027d5013b9879eadc290c1c8e718806607c75fa2a06b6ce0e38a2af22 unknown_commands=0
2026-12-02 12:41:32 UTC  DONE  all conditions hold
2026-12-02 13:07:15 UTC  DONE  all conditions hold
```
