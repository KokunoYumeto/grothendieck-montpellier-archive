# How the run worked: Q157x5_95_157-5_475

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_95_157-5_475

Page: cote 157-5, scan 475. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:04 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=13
2026-12-03 15:36:36 UTC  CROP  P02 P02_c01.jpg scan_box=884,170,1135,301 size=700x365
2026-12-03 15:36:36 UTC  CROP  P03 P03_c01.jpg scan_box=258,432,353,552 size=554x700
2026-12-03 15:36:37 UTC  CROP  P04 P04_c01.jpg scan_box=961,646,1074,757 size=700x688
2026-12-03 15:36:37 UTC  CROP  P05 P05_c01.jpg scan_box=1461,741,1629,846 size=700x438
2026-12-03 15:36:38 UTC  CROP  P09 P09_c01.jpg scan_box=253,1891,543,2035 size=700x348
2026-12-03 15:36:38 UTC  CROP  P10 P10_c01.jpg scan_box=553,1860,854,1981 size=700x281
2026-12-03 15:36:39 UTC  CROP  P11 P11_c01.jpg scan_box=1363,1777,1490,1914 size=649x700
2026-12-03 15:36:39 UTC  CROP  P12 P12_c01.jpg scan_box=734,2025,972,2161 size=700x400
2026-12-03 15:36:40 UTC  CROP  P14 P14_c01.jpg scan_box=15,2011,309,2344 size=618x700 on=G04
2026-12-03 15:37:33 UTC  CROP  P14 P14_c02.jpg scan_box=218,1845,572,2245 size=620x700 on=G04
2026-12-03 15:38:38 UTC  READINGS  places=9 letters=9 seen_sha256=647203978f75641e67f16153069540f086db65ac391bb3e01cb0041e5b4a34c8
2026-12-03 15:39:50 UTC  CROP  P09 P09_c02.jpg scan_box=423,1851,607,2009 size=700x601
2026-12-03 15:42:00 UTC  APPLY  places=9 changed=7 page_sha256=9efc04d082d529f148ecccf33e3dbc05b05585abf1de0d439cd55f14524b7aa4 answers_sha256=827a4e3386541d00b2ccecb9ee146c6fa94eafaacfb527b2b70a671996c97b7b unknown_commands=0
2026-12-03 15:42:01 UTC  DONE  all conditions hold
2026-12-03 15:52:42 UTC  CROP  X01 X01_c01.jpg scan_box=1342,276,1595,361 size=700x235 on=G01
2026-12-03 15:54:51 UTC  APPLY  places=9 changed=8 page_sha256=77f6180e356ad9b356785636ac9025cba66e369b2bcc43e32dbd1ccc5bee7609 answers_sha256=827a4e3386541d00b2ccecb9ee146c6fa94eafaacfb527b2b70a671996c97b7b unknown_commands=0
2026-12-03 15:54:51 UTC  DONE  all conditions hold
```
