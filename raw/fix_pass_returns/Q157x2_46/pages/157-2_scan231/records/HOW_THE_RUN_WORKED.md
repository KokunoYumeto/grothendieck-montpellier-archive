# How the run worked: Q157x2_46_157-2_231

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_46_157-2_231

Page: cote 157-2, scan 231. Written by tools/done.py from out/progress.log, 2026-12-03 17:15:17 UTC.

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
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:10:46 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=23
2026-12-03 17:12:00 UTC  CROP  P01 P01_c01.jpg scan_box=803,204,974,290 size=700x352
2026-12-03 17:12:00 UTC  CROP  P03 P03_c01.jpg scan_box=720,330,950,477 size=700x447
2026-12-03 17:12:00 UTC  CROP  P05 P05_c01.jpg scan_box=696,590,772,689 size=537x700
2026-12-03 17:12:00 UTC  CROP  P05 P05_c02.jpg scan_box=1028,581,1115,683 size=597x700
2026-12-03 17:12:00 UTC  CROP  P07 P07_c01.jpg scan_box=719,700,783,789 size=503x700
2026-12-03 17:12:01 UTC  CROP  P07 P07_c02.jpg scan_box=1053,685,1146,777 size=700x692
2026-12-03 17:12:01 UTC  CROP  P09 P09_c01.jpg scan_box=403,976,485,1043 size=700x572
2026-12-03 17:12:01 UTC  CROP  P14 P14_c01.jpg scan_box=1224,1295,1342,1413 size=700x700
2026-12-03 17:12:01 UTC  CROP  P14 P14_c02.jpg scan_box=1510,1286,1651,1384 size=700x487
2026-12-03 17:12:01 UTC  CROP  P15 P15_c01.jpg scan_box=520,1507,622,1587 size=700x549
2026-12-03 17:12:02 UTC  CROP  P16 P16_c01.jpg scan_box=675,1649,752,1730 size=665x700
2026-12-03 17:12:02 UTC  CROP  P17 P17_c01.jpg scan_box=759,1686,1398,1814 size=700x140
2026-12-03 17:12:02 UTC  CROP  P19 P19_c01.jpg scan_box=308,1916,490,2000 size=700x323
2026-12-03 17:12:02 UTC  CROP  P21 P21_c01.jpg scan_box=539,2080,891,2190 size=700x219
2026-12-03 17:13:05 UTC  READINGS  places=11 letters=11 seen_sha256=e826401bd4100eb46da19fc651b0b0728d63c84837147892f5f47f2caf8c0a1c
2026-12-03 17:15:17 UTC  APPLY  places=11 changed=9 page_sha256=5948d13a0983ae504534592f04d17fc9585ee7007d3fbc8aa068c7fd3c57cc59 answers_sha256=e214951a96a49908164d258ddbd5c0ce70368732e07db872269b7551911dcc8e unknown_commands=0
2026-12-03 17:15:17 UTC  DONE  all conditions hold
```
