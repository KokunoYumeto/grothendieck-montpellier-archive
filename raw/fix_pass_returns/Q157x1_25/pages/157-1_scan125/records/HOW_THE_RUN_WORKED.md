# How the run worked: Q157x1_25_157-1_125

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_25_157-1_125

Page: cote 157-1, scan 125. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:36 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=15
2026-12-03 15:24:19 UTC  CROP  P01 P01_c01.jpg scan_box=1196,132,1348,256 size=700x571 on=page.jpg
2026-12-03 15:24:19 UTC  CROP  P03 P03_c01.jpg scan_box=1167,722,1315,799 size=700x364
2026-12-03 15:24:19 UTC  CROP  P04 P04_c01.jpg scan_box=807,810,998,914 size=700x381
2026-12-03 15:24:19 UTC  CROP  P05 P05_c01.jpg scan_box=600,900,909,963 size=700x143
2026-12-03 15:24:19 UTC  CROP  P06 P06_c01.jpg scan_box=1130,1300,1243,1451 size=524x700
2026-12-03 15:24:20 UTC  CROP  P09 P09_c01.jpg scan_box=545,1696,620,1729 size=700x308
2026-12-03 15:24:20 UTC  CROP  P11 P11_c01.jpg scan_box=649,1727,709,1761 size=700x397
2026-12-03 15:24:20 UTC  CROP  P12 P12_c01.jpg scan_box=883,1722,951,1755 size=700x340
2026-12-03 15:24:21 UTC  CROP  P14 P14_c01.jpg scan_box=1067,1720,1173,1754 size=700x225
2026-12-03 15:24:21 UTC  CROP  P15 P15_c01.jpg scan_box=1274,1717,1339,1752 size=700x377
2026-12-03 15:25:41 UTC  READINGS  places=10 letters=10 seen_sha256=17703ed2ec0d878cee334137476a3a535083a5b76d04a1aa53846efb42a267ae
2026-12-03 15:26:59 UTC  CROP  P05 P05_c02.jpg scan_box=730,895,906,965 size=700x278
2026-12-03 15:27:51 UTC  APPLY  places=10 changed=8 page_sha256=ef9b580c5458b64e7aba527ea6e35587aa97855e21f5f0ae291a06879cce116d answers_sha256=9f52f0660837144e95e492595157fa2448676e371c74d89c62a13a201e88860d unknown_commands=0
2026-12-03 15:27:52 UTC  DONE  all conditions hold
```
