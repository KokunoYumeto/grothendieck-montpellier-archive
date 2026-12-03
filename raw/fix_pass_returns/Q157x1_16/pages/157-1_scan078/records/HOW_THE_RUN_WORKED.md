# How the run worked: Q157x1_16_157-1_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_16_157-1_078

Page: cote 157-1, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 17:06:10 UTC.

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
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:01:29 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=16
2026-12-03 17:02:12 UTC  CROP  P02 P02_c01.jpg scan_box=735,434,889,532 size=700x445
2026-12-03 17:02:12 UTC  CROP  P02 P02_c02.jpg scan_box=1003,434,1167,527 size=700x397
2026-12-03 17:02:13 UTC  CROP  P03 P03_c01.jpg scan_box=776,733,967,846 size=700x414
2026-12-03 17:02:13 UTC  CROP  P04 P04_c01.jpg scan_box=587,833,808,950 size=700x371
2026-12-03 17:02:13 UTC  CROP  P06 P06_c01.jpg scan_box=1212,956,1295,1029 size=700x616
2026-12-03 17:02:13 UTC  CROP  P08 P08_c01.jpg scan_box=225,1659,304,1751 size=601x700
2026-12-03 17:02:14 UTC  CROP  P11 P11_c01.jpg scan_box=1313,1649,1406,1726 size=700x580
2026-12-03 17:02:14 UTC  CROP  P14 P14_c01.jpg scan_box=1401,1888,1664,1996 size=700x287
2026-12-03 17:02:14 UTC  CROP  P18 P18_c01.jpg scan_box=17,1937,299,2347 size=481x700 on=G03
2026-12-03 17:02:15 UTC  CROP  P19 P19_c01.jpg scan_box=1393,2099,1664,2343 size=700x630 on=G03
2026-12-03 17:03:29 UTC  READINGS  places=9 letters=9 seen_sha256=63a294bae467ac01cc8e4c55af56ffc2e0846f3122a425533271aace9cf3ff59
2026-12-03 17:04:42 UTC  CROP  P18 P18_c02.jpg scan_box=3,2139,255,2353 size=700x594 on=G03
2026-12-03 17:04:43 UTC  CROP  P06 P06_c02.jpg scan_box=89,1665,198,1797 size=578x700 on=G03
2026-12-03 17:06:10 UTC  APPLY  places=9 changed=5 page_sha256=0f98c8ff254ea69d318de1f27597aa5ae4337c9f536875dbf6ebe8c3f32928b6 answers_sha256=547cb89a442dfe54d4e9f53477cd7da5574c918b51f51d501111a85b92a8051c unknown_commands=0
2026-12-03 17:06:10 UTC  DONE  all conditions hold
```
