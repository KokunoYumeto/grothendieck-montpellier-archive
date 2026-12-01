# How the run worked: N34_13_34_151

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_13_34_151

Page: cote 34, scan 151. Written by tools/done.py from out/progress.log, 2026-12-01 18:04:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:45:19 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=10
2026-12-01 17:46:15 UTC  CROP  P02 P02_c01.jpg scan_box=341,16,745,151 size=700x234
2026-12-01 17:46:15 UTC  CROP  P03 P03_c01.jpg scan_box=987,17,1588,110 size=700x108
2026-12-01 17:46:16 UTC  CROP  P14 P14_c01.jpg scan_box=641,833,1270,955 size=700x136
2026-12-01 17:46:16 UTC  CROP  P16 P16_c01.jpg scan_box=531,1102,635,1169 size=700x451
2026-12-01 17:46:17 UTC  CROP  P20 P20_c01.jpg scan_box=817,1585,969,1672 size=700x401
2026-12-01 17:46:17 UTC  CROP  P22 P22_c01.jpg scan_box=621,1732,1032,1831 size=700x169
2026-12-01 17:46:17 UTC  CROP  P25 P25_c01.jpg scan_box=470,1990,737,2078 size=700x231
2026-12-01 17:46:18 UTC  CROP  P25 P25_c02.jpg scan_box=722,1990,988,2083 size=700x245
2026-12-01 17:46:18 UTC  CROP  P25 P25_c03.jpg scan_box=1031,1962,1534,2074 size=700x156
2026-12-01 17:46:19 UTC  CROP  P32 P32_c01.jpg scan_box=28,16,255,222 size=700x635 on=G01
2026-12-01 17:46:52 UTC  CROP  P25 P25_c04.jpg scan_box=500,1997,695,2108 size=700x398
2026-12-01 17:46:52 UTC  CROP  P25 P25_c05.jpg scan_box=766,1989,914,2091 size=700x482
2026-12-01 17:47:07 UTC  READINGS  places=8 letters=15 seen_sha256=c01d44e851de3ed3541c6f44dcce6fa6e6dea94883b4793b7340414196b4191e
2026-12-01 17:47:43 UTC  APPLY-STOPPED  row P02: confidence is ''; write high, medium or low.
2026-12-01 17:47:52 UTC  APPLY  places=8 changed=2 page_sha256=2783e03575fdde3b6695d52e943922f3215bf32574c0847c7c2869530fddd000 answers_sha256=f6e49b43002ae5fb6b3df8007eb2db8d425a2488f2fb59fa200aff367deb3777 unknown_commands=0
2026-12-01 17:47:52 UTC  DONE  all conditions hold
2026-12-01 18:04:00 UTC  DONE  all conditions hold
```
