# How the run worked: Q157x3_09_157-3_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_09_157-3_042

Page: cote 157-3, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 20:13:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:07:44 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=24
2026-12-03 20:07:59 UTC  CROP  P01 P01_c01.jpg scan_box=594,165,1214,277 size=700x126
2026-12-03 20:07:59 UTC  CROP  P02 P02_c01.jpg scan_box=621,548,945,643 size=700x205
2026-12-03 20:07:59 UTC  CROP  P03 P03_c01.jpg scan_box=330,677,727,894 size=700x383
2026-12-03 20:07:59 UTC  CROP  P03 P03_c02.jpg scan_box=697,640,1211,897 size=700x350
2026-12-03 20:07:59 UTC  CROP  P03 P03_c03.jpg scan_box=1149,623,1670,883 size=700x349
2026-12-03 20:07:59 UTC  CROP  P07 P07_c01.jpg scan_box=819,1050,1080,1199 size=700x400
2026-12-03 20:07:59 UTC  CROP  P08 P08_c01.jpg scan_box=1130,1147,1420,1272 size=700x302
2026-12-03 20:07:59 UTC  CROP  P18 P18_c01.jpg scan_box=598,2051,758,2158 size=700x468
2026-12-03 20:07:59 UTC  CROP  P22 P22_c01.jpg scan_box=844,2080,1168,2222 size=700x307
2026-12-03 20:08:00 UTC  CROP  P25 P25_c01.jpg scan_box=29,768,271,1045 size=612x700 on=G02
2026-12-03 20:08:24 UTC  READINGS  places=8 letters=8 seen_sha256=cafd6b42f36156cc241af9f953305b1514303c04fc53cc3ffde1b9475075432a
2026-12-03 20:09:17 UTC  APPLY  places=8 changed=5 page_sha256=8abc8f0d5953880e3e99f85e84556d44c39a9bf5143aaf7c5fd3831192d623a3 answers_sha256=edbb53b9aa5ef956bd5fe101975f326f6a2bca40127b89ce2247e64b4e098580 unknown_commands=0
2026-12-03 20:09:17 UTC  DONE  all conditions hold
2026-12-03 20:09:28 UTC  DONE  all conditions hold
2026-12-03 20:13:59 UTC  DONE  all conditions hold
```
