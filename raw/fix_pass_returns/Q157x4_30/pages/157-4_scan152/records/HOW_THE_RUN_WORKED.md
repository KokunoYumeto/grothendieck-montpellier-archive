# How the run worked: Q157x4_30_157-4_152

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_30_157-4_152

Page: cote 157-4, scan 152. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:02 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=34
2026-12-03 15:52:03 UTC  CROP  P01 P01_c01.jpg scan_box=611,111,892,213 size=700x254
2026-12-03 15:52:04 UTC  CROP  P01 P01_c02.jpg scan_box=1055,121,1423,207 size=700x164
2026-12-03 15:52:04 UTC  CROP  P02 P02_c01.jpg scan_box=207,221,341,304 size=700x434
2026-12-03 15:52:04 UTC  CROP  P05 P05_c01.jpg scan_box=504,285,614,381 size=700x611
2026-12-03 15:52:04 UTC  CROP  P05 P05_c02.jpg scan_box=655,284,1011,364 size=700x157
2026-12-03 15:52:05 UTC  CROP  P06 P06_c01.jpg scan_box=465,474,582,538 size=700x383
2026-12-03 15:52:05 UTC  CROP  P07 P07_c01.jpg scan_box=816,438,999,518 size=700x306
2026-12-03 15:52:05 UTC  CROP  P22 P22_c01.jpg scan_box=253,1520,625,1616 size=700x181
2026-12-03 15:52:05 UTC  CROP  P23 P23_c01.jpg scan_box=587,1749,723,1849 size=700x515
2026-12-03 15:53:23 UTC  READINGS  places=7 letters=7 seen_sha256=5576f3a7f84ae9890b1877ca1e426ed5842975f50e28c21150b5ef07d0f5e03b
2026-12-03 15:54:10 UTC  CROP  X02 X02_c01.jpg scan_box=234,929,605,1020 size=700x172 on=G02
2026-12-03 15:55:20 UTC  APPLY  places=7 changed=7 page_sha256=c0035b9736ceb4e88258409bb7b2dcc2fd0af47c863d48ab9d8e9c3f363dd593 answers_sha256=9564d2195bfe736a3c94b2d70408389c3f2a0ef7e22e51371630dd0f2a0f6c69 unknown_commands=0
2026-12-03 15:55:20 UTC  DONE  all conditions hold
2026-12-03 16:06:56 UTC  DONE  all conditions hold
```
