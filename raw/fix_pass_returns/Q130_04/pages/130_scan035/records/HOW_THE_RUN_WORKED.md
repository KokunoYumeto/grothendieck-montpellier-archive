# How the run worked: Q130_04_130_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_04_130_035

Page: cote 130, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:52 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=25
2026-12-02 12:48:50 UTC  CROP  P03 P03_c01.jpg scan_box=627,360,860,463 size=700x309
2026-12-02 12:48:50 UTC  CROP  P07 P07_c01.jpg scan_box=632,663,1176,736 size=700x94
2026-12-02 12:48:51 UTC  CROP  P08 P08_c01.jpg scan_box=416,704,497,763 size=700x510
2026-12-02 12:48:51 UTC  CROP  P10 P10_c01.jpg scan_box=744,737,1105,799 size=700x120
2026-12-02 12:48:51 UTC  CROP  P11 P11_c01.jpg scan_box=1277,775,1577,872 size=700x226
2026-12-02 12:48:52 UTC  CROP  P13 P13_c01.jpg scan_box=769,1113,832,1170 size=700x633
2026-12-02 12:48:52 UTC  CROP  P15 P15_c01.jpg scan_box=1054,1281,1142,1346 size=700x517
2026-12-02 12:48:52 UTC  CROP  P18 P18_c01.jpg scan_box=497,1393,671,1496 size=700x414
2026-12-02 12:48:53 UTC  CROP  P19 P19_c01.jpg scan_box=1443,1388,1573,1464 size=700x409
2026-12-02 12:48:53 UTC  CROP  P20 P20_c01.jpg scan_box=678,1516,812,1582 size=700x345
2026-12-02 12:48:53 UTC  CROP  P21 P21_c01.jpg scan_box=990,1626,1104,1696 size=700x430
2026-12-02 12:48:54 UTC  CROP  P22 P22_c01.jpg scan_box=1251,1735,1339,1795 size=700x477
2026-12-02 12:48:54 UTC  CROP  P23 P23_c01.jpg scan_box=713,1893,927,1984 size=700x298
2026-12-02 12:48:54 UTC  CROP  P23 P23_c02.jpg scan_box=963,1902,1099,2014 size=700x576
2026-12-02 12:48:55 UTC  CROP  P24 P24_c01.jpg scan_box=381,2008,722,2103 size=700x195
2026-12-02 12:50:57 UTC  READINGS  places=14 letters=28 seen_sha256=bd8436e1f201be6928f1809ad687d5a3cca4bf439f44931d7f95e15932a4f898
2026-12-02 12:53:17 UTC  CROP  P22 P22_c02.jpg scan_box=959,1727,1191,1795 size=700x205
2026-12-02 12:54:50 UTC  APPLY  places=14 changed=5 page_sha256=934b6f93ef8070ecfff1d92c643d43289c467954aadb492b7bdee9059c75b208 answers_sha256=d3ea6ff2458d6c183c937020c8dfd561ccc71b27c9363c96b474f5d1e6a64e9d unknown_commands=1
2026-12-02 12:54:50 UTC  DONE  all conditions hold
2026-12-02 12:55:55 UTC  DONE  all conditions hold
```
