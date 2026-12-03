# How the run worked: Q57_23_57_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_23_57_120

Page: cote 57, scan 120. Written by tools/done.py from out/progress.log, 2026-12-03 14:16:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:11:05 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=18
2026-12-03 14:12:49 UTC  CROP  P02 P02_c01.jpg scan_box=1374,224,1730,318 size=700x185
2026-12-03 14:12:49 UTC  CROP  P04 P04_c01.jpg scan_box=219,384,664,496 size=700x176
2026-12-03 14:12:49 UTC  CROP  P06 P06_c01.jpg scan_box=1383,409,1741,496 size=700x170
2026-12-03 14:12:49 UTC  CROP  P06 P06_c02.jpg scan_box=320,517,517,605 size=700x313
2026-12-03 14:12:49 UTC  CROP  P07 P07_c01.jpg scan_box=947,599,1144,674 size=700x266
2026-12-03 14:12:49 UTC  CROP  P09 P09_c01.jpg scan_box=1100,827,1234,935 size=700x564
2026-12-03 14:12:50 UTC  CROP  P11 P11_c01.jpg scan_box=362,1175,743,1274 size=700x182
2026-12-03 14:12:50 UTC  CROP  P14 P14_c01.jpg scan_box=552,1516,1254,1599 size=700x83
2026-12-03 14:12:50 UTC  CROP  P15 P15_c01.jpg scan_box=1550,1622,1736,1717 size=700x358
2026-12-03 14:12:50 UTC  CROP  P16 P16_c01.jpg scan_box=1474,1851,1656,1933 size=700x315
2026-12-03 14:12:50 UTC  CROP  P19 P19_c01.jpg scan_box=1406,39,1727,150 size=700x242
2026-12-03 14:12:50 UTC  CROP  P19 P19_c02.jpg scan_box=1474,127,1740,237 size=700x289 on=G01
2026-12-03 14:12:51 UTC  CROP  P20 P20_c01.jpg scan_box=33,837,294,1109 size=672x700
2026-12-03 14:12:51 UTC  CROP  P20 P20_c02.jpg scan_box=11,1071,373,1290 size=700x423 on=page.jpg
2026-12-03 14:14:26 UTC  READINGS  places=11 letters=22 seen_sha256=d3a2238aa23d32b618321bcf97e7faa3255dbc2b7755a37526f7d90ee6efbf67
2026-12-03 14:16:50 UTC  APPLY  places=11 changed=5 page_sha256=7cac9a193fe02409abaddcbed0ac8af89c113489a57486ed063990d7606c100b answers_sha256=9db83dbd4788c17be6652fcbbcfdac5e6c6f677cc0f0e3b872cea392d85e18ef unknown_commands=0
2026-12-03 14:16:50 UTC  DONE  all conditions hold
```
