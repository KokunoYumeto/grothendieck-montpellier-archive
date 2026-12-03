# How the run worked: Q57_10_57_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_10_57_081

Page: cote 57, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 15:01:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:55:52 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=15
2026-12-03 14:57:15 UTC  CROP  P01 P01_c01.jpg scan_box=278,208,370,304 size=671x700
2026-12-03 14:57:15 UTC  CROP  P02 P02_c01.jpg scan_box=313,260,415,317 size=700x391
2026-12-03 14:57:15 UTC  CROP  P03 P03_c01.jpg scan_box=909,106,1045,221 size=700x592
2026-12-03 14:57:16 UTC  CROP  P04 P04_c01.jpg scan_box=574,266,886,327 size=700x137
2026-12-03 14:57:16 UTC  CROP  P05 P05_c01.jpg scan_box=1505,304,1571,361 size=700x605
2026-12-03 14:57:16 UTC  CROP  P08 P08_c01.jpg scan_box=1160,631,1369,802 size=700x573
2026-12-03 14:57:16 UTC  CROP  P09 P09_c01.jpg scan_box=969,1078,1631,1250 size=700x182 on=page.jpg
2026-12-03 14:57:17 UTC  CROP  P10 P10_c01.jpg scan_box=1074,1317,1517,1423 size=700x167 on=G05
2026-12-03 14:57:17 UTC  CROP  P11 P11_c01.jpg scan_box=1478,1448,1547,1518 size=690x700
2026-12-03 14:57:17 UTC  CROP  P13 P13_c01.jpg scan_box=232,1673,812,1749 size=700x92
2026-12-03 14:57:17 UTC  CROP  P15 P15_c01.jpg scan_box=365,1906,534,1992 size=700x356
2026-12-03 14:57:18 UTC  CROP  P16 P16_c01.jpg scan_box=19,369,575,484 size=700x145 on=G01
2026-12-03 14:57:18 UTC  CROP  P18 P18_c01.jpg scan_box=24,463,575,563 size=700x127 on=G01
2026-12-03 14:58:24 UTC  READINGS  places=13 letters=26 seen_sha256=66d71701f1913817c9e0c589b367526eba1026b9df731c84d84e47ae7152cf33
2026-12-03 14:59:40 UTC  CROP  P09 P09_c02.jpg scan_box=1152,975,1245,1061 size=700x647 on=G04
2026-12-03 14:59:40 UTC  CROP  P16 P16_c02.jpg scan_box=413,434,530,492 size=700x347 on=G01
2026-12-03 14:59:41 UTC  CROP  P18 P18_c02.jpg scan_box=211,199,497,346 size=700x360 on=G01
2026-12-03 14:59:41 UTC  CROP  P08 P08_c02.jpg scan_box=478,741,624,850 size=700x523
2026-12-03 15:01:50 UTC  APPLY  places=13 changed=5 page_sha256=5e897b665775eedeff57f9e3891ed481430eef26a0c141f35e3be815572ee37c answers_sha256=73c4bdefcf0bfaed6c0853db860b6c0c0f62b0cd2f0daa5de202384db85ebb03 unknown_commands=0
2026-12-03 15:01:51 UTC  DONE  all conditions hold
```
