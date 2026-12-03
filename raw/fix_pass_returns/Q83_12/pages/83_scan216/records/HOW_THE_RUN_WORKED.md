# How the run worked: Q83_12_83_216

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_12_83_216

Page: cote 83, scan 216. Written by tools/done.py from out/progress.log, 2026-12-03 18:56:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: X03 (none (G08 x1.00)), X04 (none (G08 x1.00)).

## The log

```
2026-12-03 18:45:31 UTC  PLACES  places=10 pictures=8 his=0 placed_by_map=37
2026-12-03 18:46:37 UTC  CROP  P02 P02_c01.jpg scan_box=923,99,1172,177 size=700x219
2026-12-03 18:46:37 UTC  CROP  P03 P03_c01.jpg scan_box=518,195,1042,266 size=700x95
2026-12-03 18:46:37 UTC  CROP  P11 P11_c01.jpg scan_box=1591,811,1675,864 size=700x442
2026-12-03 18:46:37 UTC  CROP  P26 P26_c01.jpg scan_box=1458,1554,1601,1610 size=700x274
2026-12-03 18:46:37 UTC  CROP  P28 P28_c01.jpg scan_box=1361,1659,1611,1717 size=700x162
2026-12-03 18:46:37 UTC  CROP  P32 P32_c01.jpg scan_box=1296,1768,1386,1822 size=700x420
2026-12-03 18:46:38 UTC  CROP  P33 P33_c01.jpg scan_box=1513,1939,1605,2002 size=700x479
2026-12-03 18:46:38 UTC  CROP  P34 P34_c01.jpg scan_box=162,2049,293,2120 size=700x379
2026-12-03 18:46:38 UTC  CROP  P35 P35_c01.jpg scan_box=1008,2121,1105,2178 size=700x411
2026-12-03 18:46:38 UTC  CROP  P37 P37_c01.jpg scan_box=689,2188,743,2238 size=700x648
2026-12-03 18:48:12 UTC  READINGS  places=10 letters=10 seen_sha256=9f06d0c6cead8c6b15e20e626ba85c60b50cc9cbe3456b7516e35f3b217afe77
2026-12-03 18:48:12 UTC  CROP  P08 P08_c01.jpg scan_box=136,577,261,637 size=700x336
2026-12-03 18:48:12 UTC  CROP  P22 P22_c01.jpg scan_box=684,1333,855,1396 size=700x258
2026-12-03 18:51:17 UTC  APPLY  places=10 changed=12 page_sha256=cac22e19395ea7945e9b7808ae351624323c1ce94c858694eb079d02385e729a answers_sha256=68ed9c0f17ad06112bfd2520bc431bc3c921a7606fa341ec3cc7a7a3ca2a252c unknown_commands=0
2026-12-03 18:51:17 UTC  DONE  all conditions hold
2026-12-03 18:56:10 UTC  DONE  all conditions hold
```
