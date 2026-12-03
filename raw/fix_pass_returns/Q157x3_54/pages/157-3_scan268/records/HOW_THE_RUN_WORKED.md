# How the run worked: Q157x3_54_157-3_268

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_54_157-3_268

Page: cote 157-3, scan 268. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:04 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=17
2026-12-03 16:01:15 UTC  CROP  P01 P01_c01.jpg scan_box=513,173,609,258 size=700x620
2026-12-03 16:01:15 UTC  CROP  P02 P02_c01.jpg scan_box=1200,153,1274,238 size=609x700
2026-12-03 16:01:15 UTC  CROP  P05 P05_c01.jpg scan_box=492,502,784,742 size=700x575
2026-12-03 16:01:15 UTC  CROP  P05 P05_c02.jpg scan_box=537,735,871,851 size=700x243
2026-12-03 16:01:15 UTC  CROP  P05 P05_c03.jpg scan_box=1262,460,1552,746 size=700x690
2026-12-03 16:01:16 UTC  CROP  P06 P06_c01.jpg scan_box=228,1143,320,1235 size=700x700
2026-12-03 16:01:16 UTC  CROP  P07 P07_c01.jpg scan_box=896,1273,1093,1349 size=700x270
2026-12-03 16:01:16 UTC  CROP  P08 P08_c01.jpg scan_box=818,1307,1150,1404 size=700x205
2026-12-03 16:01:16 UTC  CROP  P10 P10_c01.jpg scan_box=1266,1344,1416,1433 size=700x415
2026-12-03 16:01:16 UTC  CROP  P12 P12_c01.jpg scan_box=878,1551,1161,1649 size=700x242
2026-12-03 16:01:16 UTC  CROP  P13 P13_c01.jpg scan_box=1568,1603,1653,1705 size=583x700
2026-12-03 16:01:17 UTC  CROP  P14 P14_c01.jpg scan_box=445,1802,554,1887 size=700x546
2026-12-03 16:01:17 UTC  CROP  P18 P18_c01.jpg scan_box=913,1002,1165,1233 size=700x642
2026-12-03 16:02:52 UTC  READINGS  places=11 letters=11 seen_sha256=e0f23ce16c890558207d9825e67350bedc3af8216fe2ab53813f1b24a7b88c6b
2026-12-03 16:05:17 UTC  APPLY  places=11 changed=10 page_sha256=d72d4f3bc2f2d965b666771df4b63bfbb9863f6de258dbec0d4e9b7333016b07 answers_sha256=25af01a8b39babef3c856a4f0daf435a0163cc0437d1f79cd281325ec13e375b unknown_commands=0
2026-12-03 16:05:17 UTC  DONE  all conditions hold
2026-12-03 16:24:09 UTC  DONE  all conditions hold
```
