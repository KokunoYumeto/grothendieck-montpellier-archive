# How the run worked: Q157x5a_13_157-5_590

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_13_157-5_590

Page: cote 157-5, scan 590. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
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
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:29 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=10
2026-12-03 16:09:43 UTC  CROP  P01 P01_c01.jpg scan_box=1139,105,1537,258 size=700x269
2026-12-03 16:09:43 UTC  CROP  P02 P02_c01.jpg scan_box=368,190,494,278 size=700x489
2026-12-03 16:09:44 UTC  CROP  P03 P03_c01.jpg scan_box=534,442,733,585 size=700x503
2026-12-03 16:09:44 UTC  CROP  P03 P03_c02.jpg scan_box=734,447,841,577 size=576x700
2026-12-03 16:09:44 UTC  CROP  P03 P03_c03.jpg scan_box=1009,620,1181,732 size=700x456
2026-12-03 16:09:44 UTC  CROP  P03 P03_c04.jpg scan_box=1244,826,1423,953 size=700x497
2026-12-03 16:09:44 UTC  CROP  P04 P04_c01.jpg scan_box=936,995,1192,1152 size=700x429
2026-12-03 16:09:45 UTC  CROP  P05 P05_c01.jpg scan_box=294,1173,861,1294 size=700x149
2026-12-03 16:09:45 UTC  CROP  P06 P06_c01.jpg scan_box=1161,1128,1353,1272 size=700x525
2026-12-03 16:09:45 UTC  CROP  P07 P07_c01.jpg scan_box=1359,1122,1513,1223 size=700x459
2026-12-03 16:09:45 UTC  CROP  P08 P08_c01.jpg scan_box=586,1345,829,1463 size=700x340
2026-12-03 16:09:45 UTC  CROP  P11 P11_c01.jpg scan_box=272,2052,506,2264 size=700x634
2026-12-03 16:09:46 UTC  CROP  P12 P12_c01.jpg scan_box=1451,2149,1677,2252 size=700x319
2026-12-03 16:09:46 UTC  CROP  P13 P13_c01.jpg scan_box=714,2245,1001,2347 size=700x249
2026-12-03 16:10:42 UTC  CROP  P01 P01_c02.jpg scan_box=1214,38,1587,207 size=700x317
2026-12-03 16:11:11 UTC  READINGS  places=11 letters=11 seen_sha256=03f834982c380574900c72cd3b2d3179c0316d0744b0588ead8454184af3bbb5
2026-12-03 16:12:39 UTC  CROP  X01 X01_c01.jpg scan_box=749,163,1096,283 size=700x242 on=G01
2026-12-03 16:14:09 UTC  APPLY  places=11 changed=11 page_sha256=e7cf46e64a28d1b7f6165fd1121dbba8dd120e2d87c48c039955b5c1c9fd2a7d answers_sha256=397e3bf8f6a4db9a6411bb2171069a634d1f70748a5b50c15f1acc2cdd8759e0 unknown_commands=0
2026-12-03 16:14:09 UTC  DONE  all conditions hold
```
