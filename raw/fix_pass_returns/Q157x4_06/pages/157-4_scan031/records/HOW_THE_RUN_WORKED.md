# How the run worked: Q157x4_06_157-4_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_06_157-4_031

Page: cote 157-4, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 20:16:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:15:14 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-03 20:15:27 UTC  CROP  P01 P01_c01.jpg scan_box=344,61,818,206 size=700x214
2026-12-03 20:15:27 UTC  CROP  P01 P01_c02.jpg scan_box=958,45,1625,197 size=700x160
2026-12-03 20:15:27 UTC  CROP  P02 P02_c01.jpg scan_box=346,227,937,463 size=700x280
2026-12-03 20:15:27 UTC  CROP  P02 P02_c02.jpg scan_box=971,178,1627,376 size=700x211
2026-12-03 20:15:27 UTC  CROP  P02 P02_c03.jpg scan_box=987,344,1668,557 size=700x219
2026-12-03 20:15:34 UTC  CROP  P04 P04_c01.jpg scan_box=846,616,1211,749 size=700x255
2026-12-03 20:15:34 UTC  CROP  P05 P05_c01.jpg scan_box=262,789,535,886 size=700x249
2026-12-03 20:15:34 UTC  CROP  P07 P07_c01.jpg scan_box=769,1440,1098,1591 size=700x321
2026-12-03 20:15:34 UTC  CROP  P08 P08_c01.jpg scan_box=1284,1595,1533,1755 size=700x450
2026-12-03 20:15:34 UTC  CROP  P12 P12_c01.jpg scan_box=482,2042,829,2163 size=700x244
2026-12-03 20:15:34 UTC  CROP-REFUSED  P15 used=10 cap=10
2026-12-03 20:15:49 UTC  READINGS  places=8 letters=8 seen_sha256=22800449080d87e956c2ed9253f53d9393acce28186327cc6bd2a36a63d7cad4
2026-12-03 20:15:58 UTC  CROP  X01 X01_c01.jpg scan_box=628,1706,933,1833 size=700x291 on=G04
2026-12-03 20:16:35 UTC  APPLY  places=8 changed=6 page_sha256=305f60f0af34e4b163f5c0e843c5d9d379b82cfb33119b7b45186fb5aa7c1cde answers_sha256=51ccc52e1fbfa9ff40ba8471206d7a16b80e0dced54f595f27bf7b81b98e5f75 unknown_commands=0
2026-12-03 20:16:35 UTC  DONE  all conditions hold
2026-12-03 20:16:51 UTC  DONE  all conditions hold
```
