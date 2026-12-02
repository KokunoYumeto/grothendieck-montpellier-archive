# How the run worked: P79_27_79_255

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_27_79_255

Page: cote 79, scan 255. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: P04 (none (G01 x0.81)).

## The log

```
2026-12-02 08:02:17 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=16
2026-12-02 08:10:27 UTC  CROP  P01 P01_c01.jpg scan_box=319,32,485,136 size=700x439
2026-12-02 08:10:27 UTC  CROP  P02 P02_c01.jpg scan_box=894,135,1235,221 size=700x177
2026-12-02 08:10:27 UTC  CROP  P03 P03_c01.jpg scan_box=1356,224,1442,305 size=700x659
2026-12-02 08:10:27 UTC  CROP  P05 P05_c01.jpg scan_box=846,380,1311,529 size=700x224
2026-12-02 08:10:27 UTC  CROP  P06 P06_c01.jpg scan_box=311,777,986,905 size=700x133
2026-12-02 08:10:28 UTC  CROP  P07 P07_c01.jpg scan_box=622,869,945,964 size=700x206
2026-12-02 08:10:28 UTC  CROP  P07 P07_c02.jpg scan_box=1139,838,1523,947 size=700x199
2026-12-02 08:10:28 UTC  CROP  P10 P10_c01.jpg scan_box=55,1383,212,1504 size=700x539
2026-12-02 08:10:28 UTC  CROP  P10 P10_c02.jpg scan_box=826,1522,1228,1608 size=700x150
2026-12-02 08:10:28 UTC  CROP  P12 P12_c01.jpg scan_box=1191,1716,1562,1811 size=700x179
2026-12-02 08:10:28 UTC  CROP  P13 P13_c01.jpg scan_box=1029,1804,1304,1879 size=700x191
2026-12-02 08:10:29 UTC  CROP  P14 P14_c01.jpg scan_box=318,1920,851,2085 size=700x217
2026-12-02 08:10:29 UTC  CROP  P14 P14_c02.jpg scan_box=838,1908,1350,2021 size=700x154
2026-12-02 08:10:31 UTC  CROP  P15 P15_c01.jpg scan_box=1272,1957,1595,2086 size=700x280
2026-12-02 08:10:32 UTC  CROP  P15 P15_c02.jpg scan_box=283,2076,858,2207 size=700x159
2026-12-02 08:10:32 UTC  CROP  P17 P17_c01.jpg scan_box=18,16,411,493 size=577x700 on=G01
2026-12-02 08:10:33 UTC  CROP  P17 P17_c02.jpg scan_box=0,377,326,843 size=490x700 on=G02
2026-12-02 08:14:48 UTC  READINGS  places=14 letters=27 seen_sha256=9eafdd8a28f8350eeafa8cf0d74af222d1cfebcd32c09eb0a4d904b2f3ae9b69
2026-12-02 08:17:54 UTC  APPLY  places=14 changed=8 page_sha256=388e249cbda86b32118e92ff823643b5a8c71713ea01967c1ed28a4786fb83cc answers_sha256=38cccf22004dd4612456349b8fb7070d99ae1ea07b0d3ba2be796beb0acbfd0b unknown_commands=0
2026-12-02 08:17:54 UTC  DONE  all conditions hold
2026-12-02 08:32:18 UTC  APPLY  places=14 changed=8 page_sha256=388e249cbda86b32118e92ff823643b5a8c71713ea01967c1ed28a4786fb83cc answers_sha256=c96f1cd158078a4715575f8ef703d56e88176e84a98d2b05e2a7f5b06f8ae08d unknown_commands=0
2026-12-02 08:32:18 UTC  DONE  all conditions hold
2026-12-02 08:35:58 UTC  DONE  all conditions hold
```
