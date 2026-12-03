# How the run worked: Q156x8_11_156-8_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_11_156-8_056

Page: cote 156-8, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 14:23:47 UTC.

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
| a letter | 3 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:17:33 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=21
2026-12-03 14:19:33 UTC  CROP  P01 P01_c01.jpg scan_box=686,111,865,183 size=700x282
2026-12-03 14:19:33 UTC  CROP  P02 P02_c01.jpg scan_box=834,211,928,283 size=700x536
2026-12-03 14:19:33 UTC  CROP  P03 P03_c01.jpg scan_box=823,352,932,422 size=700x450
2026-12-03 14:19:33 UTC  CROP  P05 P05_c01.jpg scan_box=462,518,984,608 size=700x121
2026-12-03 14:19:33 UTC  CROP  P07 P07_c01.jpg scan_box=519,681,1257,763 size=700x78
2026-12-03 14:19:33 UTC  CROP  P11 P11_c01.jpg scan_box=807,1348,1055,1426 size=700x220
2026-12-03 14:19:34 UTC  CROP  P12 P12_c01.jpg scan_box=685,1431,775,1508 size=700x599
2026-12-03 14:19:34 UTC  CROP  P13 P13_c01.jpg scan_box=1023,1593,1276,1684 size=700x252
2026-12-03 14:19:34 UTC  CROP  P14 P14_c01.jpg scan_box=1308,1579,1617,1669 size=700x204
2026-12-03 14:19:34 UTC  CROP  P16 P16_c01.jpg scan_box=297,1809,827,1889 size=700x106
2026-12-03 14:19:34 UTC  CROP  P17 P17_c01.jpg scan_box=852,1855,986,1932 size=700x402
2026-12-03 14:19:34 UTC  CROP  P18 P18_c01.jpg scan_box=745,2000,938,2090 size=700x326
2026-12-03 14:19:34 UTC  CROP  P18 P18_c02.jpg scan_box=1304,1965,1485,2071 size=700x410
2026-12-03 14:19:35 UTC  CROP  P19 P19_c01.jpg scan_box=572,2158,694,2230 size=700x413
2026-12-03 14:19:35 UTC  CROP  P20 P20_c01.jpg scan_box=295,2224,537,2325 size=700x292
2026-12-03 14:20:34 UTC  READINGS  places=15 letters=27 seen_sha256=469971bbef4282d9de90235df1e19fb9d8497a3eee90a958593ca4b18136e61c
2026-12-03 14:21:32 UTC  CROP  X01 X01_c01.jpg scan_box=548,1522,736,1606 size=700x313 on=G04
2026-12-03 14:21:32 UTC  CROP  P19 P19_c02.jpg scan_box=1023,2144,1144,2186 size=700x243
2026-12-03 14:23:47 UTC  APPLY  places=15 changed=11 page_sha256=199e67db49392ce573a9948732eb42f87eadc8e66e78aaa471a90da34b397088 answers_sha256=b69a94e34a3ec9624bc71c85bdc6812ff35ce7f4659f97f29d73746cd92df359 unknown_commands=0
2026-12-03 14:23:47 UTC  DONE  all conditions hold
```
