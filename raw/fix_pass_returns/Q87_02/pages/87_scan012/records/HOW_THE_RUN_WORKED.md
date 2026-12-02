# How the run worked: Q87_02_87_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_02_87_012

Page: cote 87, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:29 UTC.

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
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:16:35 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=27
2026-12-02 13:18:41 UTC  CROP  P02 P02_c01.jpg scan_box=949,241,1068,318 size=700x453
2026-12-02 13:18:41 UTC  CROP  P07 P07_c01.jpg scan_box=1481,596,1601,685 size=700x519
2026-12-02 13:18:42 UTC  CROP  P08 P08_c01.jpg scan_box=1191,691,1399,781 size=700x303
2026-12-02 13:18:42 UTC  CROP  P09 P09_c01.jpg scan_box=286,831,342,902 size=552x700
2026-12-02 13:18:42 UTC  CROP  P11 P11_c01.jpg scan_box=656,884,848,978 size=700x343 on=G02
2026-12-02 13:18:43 UTC  CROP  P16 P16_c01.jpg scan_box=1306,999,1522,1111 size=700x363 on=G02
2026-12-02 13:18:43 UTC  CROP  P17 P17_c01.jpg scan_box=1319,1112,1657,1213 size=700x209
2026-12-02 13:18:43 UTC  CROP  P18 P18_c01.jpg scan_box=596,1273,827,1379 size=700x321
2026-12-02 13:18:43 UTC  CROP  P18 P18_c02.jpg scan_box=1007,1237,1143,1348 size=700x571
2026-12-02 13:18:43 UTC  CROP  P20 P20_c01.jpg scan_box=1020,2062,1300,2150 size=700x220
2026-12-02 13:18:44 UTC  CROP  P21 P21_c01.jpg scan_box=1466,2072,1562,2148 size=700x554
2026-12-02 13:18:44 UTC  CROP  P23 P23_c01.jpg scan_box=566,2170,827,2242 size=700x193
2026-12-02 13:18:44 UTC  CROP  P25 P25_c01.jpg scan_box=1185,2172,1313,2250 size=700x427
2026-12-02 13:18:44 UTC  CROP  P27 P27_c01.jpg scan_box=1274,2240,1447,2321 size=700x328
2026-12-02 13:18:44 UTC  CROP  P27 P27_c02.jpg scan_box=1530,2243,1650,2328 size=700x496
2026-12-02 13:21:37 UTC  CROP  P02 P02_c02.jpg scan_box=366,2080,415,2139 size=581x700 on=G03
2026-12-02 13:21:37 UTC  CROP  P02 P02_c03.jpg scan_box=318,1675,498,1771 size=700x373 on=page
2026-12-02 13:22:50 UTC  READINGS  places=14 letters=26 seen_sha256=1b854f67717d82d69eb2ccbdfe9a36b61f4bbf8bdf0857c2d6864e7842a50586
2026-12-02 13:28:32 UTC  APPLY  places=14 changed=5 page_sha256=9a0fc7ff5545e8a9937d4e1946999bff453c732f8eb65435bc64761f9aa4bcbe answers_sha256=746da4b35c25ccc209d16036bc33877152ba397a638f00bd4f81398fb648ec30 unknown_commands=0
2026-12-02 13:28:32 UTC  DONE  all conditions hold
2026-12-02 13:30:29 UTC  DONE  all conditions hold
```
