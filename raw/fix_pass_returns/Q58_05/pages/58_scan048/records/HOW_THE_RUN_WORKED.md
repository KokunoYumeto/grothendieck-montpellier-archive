# How the run worked: Q58_05_58_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_05_58_048

Page: cote 58, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 5 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:49 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=24
2026-12-02 11:35:47 UTC  CROP  P02 P02_c01.jpg scan_box=540,280,1093,350 size=700x89
2026-12-02 11:35:47 UTC  CROP  P03 P03_c01.jpg scan_box=461,390,681,448 size=700x185
2026-12-02 11:35:47 UTC  CROP  P04 P04_c01.jpg scan_box=688,391,928,448 size=700x166
2026-12-02 11:35:47 UTC  CROP  P07 P07_c01.jpg scan_box=376,473,518,554 size=700x399
2026-12-02 11:35:47 UTC  CROP  P08 P08_c01.jpg scan_box=518,471,713,545 size=700x266
2026-12-02 11:35:48 UTC  CROP  P10 P10_c01.jpg scan_box=283,564,439,649 size=700x381
2026-12-02 11:35:48 UTC  CROP  P14 P14_c01.jpg scan_box=538,767,1041,837 size=700x97
2026-12-02 11:35:48 UTC  CROP  P15 P15_c01.jpg scan_box=1187,761,1397,846 size=700x283
2026-12-02 11:35:48 UTC  CROP  P17 P17_c01.jpg scan_box=430,933,572,989 size=700x276
2026-12-02 11:35:48 UTC  CROP  P19 P19_c01.jpg scan_box=741,1059,1210,1113 size=700x81
2026-12-02 11:35:48 UTC  CROP  P20 P20_c01.jpg scan_box=581,1149,737,1223 size=700x332
2026-12-02 11:35:49 UTC  CROP  P21 P21_c01.jpg scan_box=737,1147,908,1217 size=700x287
2026-12-02 11:35:49 UTC  CROP  P22 P22_c01.jpg scan_box=949,1148,1060,1222 size=700x467
2026-12-02 11:35:49 UTC  CROP  P23 P23_c01.jpg scan_box=409,1254,839,1428 size=700x283
2026-12-02 11:35:49 UTC  CROP  P23 P23_c02.jpg scan_box=838,1250,1128,1426 size=700x425
2026-12-02 11:35:49 UTC  CROP  P24 P24_c01.jpg scan_box=1037,1452,1427,1521 size=700x124
2026-12-02 11:35:49 UTC  CROP  X01 X01_c01.jpg scan_box=1377,394,1570,457 size=700x228 on=G01
2026-12-02 11:36:43 UTC  CROP  P23 P23_c03.jpg scan_box=234,1348,350,1442 size=700x567
2026-12-02 11:36:43 UTC  CROP  P01 P01_c01.jpg scan_box=631,176,865,255 size=700x236
2026-12-02 11:37:31 UTC  READINGS  places=17 letters=34 seen_sha256=783f157f68f234e610cf637c59cf4f8212efef301f75081bf710862f53bd7b32
2026-12-02 11:38:31 UTC  CROP  X01 X01_c02.jpg scan_box=641,463,974,543 size=700x168 on=G01
2026-12-02 11:39:44 UTC  APPLY  places=17 changed=10 page_sha256=159da11429664b81ad398981974578c448ae6efaefffe293d3900272367ce560 answers_sha256=8ec5a193e706774554d3a79878d419eeebf24e809049d652415085ad1689d19a unknown_commands=0
2026-12-02 11:39:44 UTC  DONE  all conditions hold
2026-12-02 12:01:33 UTC  APPLY  places=17 changed=10 page_sha256=159da11429664b81ad398981974578c448ae6efaefffe293d3900272367ce560 answers_sha256=7188ad24e88a4ed1a797ab92fb9d90d242112a97518d1ab2ac319d7a3e9ebd77 unknown_commands=0
2026-12-02 12:01:33 UTC  DONE  all conditions hold
2026-12-02 12:02:43 UTC  DONE  all conditions hold
```
