# How the run worked: Q157x1_13_157-1_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_13_157-1_065

Page: cote 157-1, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:08 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=27
2026-12-03 15:45:50 UTC  CROP  P01 P01_c01.jpg scan_box=230,38,704,194 size=700x230
2026-12-03 15:45:50 UTC  CROP  P04 P04_c01.jpg scan_box=1099,265,1265,344 size=700x333
2026-12-03 15:45:51 UTC  CROP  P06 P06_c01.jpg scan_box=1345,237,1590,331 size=700x269
2026-12-03 15:45:52 UTC  CROP  P08 P08_c01.jpg scan_box=221,317,483,600 size=648x700
2026-12-03 15:45:52 UTC  CROP  P11 P11_c01.jpg scan_box=277,693,576,789 size=700x225
2026-12-03 15:45:53 UTC  CROP  P13 P13_c01.jpg scan_box=698,762,845,857 size=700x452
2026-12-03 15:45:54 UTC  CROP  P14 P14_c01.jpg scan_box=1049,800,1199,913 size=700x527
2026-12-03 15:45:55 UTC  CROP  P18 P18_c01.jpg scan_box=1399,1333,1607,1440 size=700x360 on=G02
2026-12-03 15:45:56 UTC  CROP  P20 P20_c01.jpg scan_box=240,1571,416,1721 size=700x597
2026-12-03 15:45:56 UTC  CROP  P21 P21_c01.jpg scan_box=290,1962,780,2089 size=700x181
2026-12-03 15:45:57 UTC  CROP  P22 P22_c01.jpg scan_box=765,1980,911,2066 size=700x412
2026-12-03 15:45:58 UTC  CROP  P23 P23_c01.jpg scan_box=1138,1927,1616,2023 size=700x141
2026-12-03 15:45:59 UTC  CROP  P24 P24_c01.jpg scan_box=577,2094,895,2220 size=700x277
2026-12-03 15:46:00 UTC  CROP  P25 P25_c01.jpg scan_box=505,2215,1016,2328 size=700x155
2026-12-03 15:46:01 UTC  CROP  P28 P28_c01.jpg scan_box=23,965,196,1237 size=445x700 on=page.jpg
2026-12-03 15:46:01 UTC  CROP  P29 P29_c01.jpg scan_box=18,1871,329,2339 size=465x700 on=G04
2026-12-03 15:46:02 UTC  CROP  P29 P29_c02.jpg scan_box=16,1417,334,1879 size=482x700 on=G04
2026-12-03 15:47:50 UTC  CROP  P29 P29_c03.jpg scan_box=23,982,315,1561 size=353x700 on=G02
2026-12-03 15:48:23 UTC  READINGS  places=16 letters=16 seen_sha256=6f63e94180a1997a2167f5ae36dbce6b205bf6f7bb65657dfe3f6f6521c9ba31
2026-12-03 15:53:04 UTC  APPLY  places=16 changed=14 page_sha256=c3eb2324a272255d8d53ecf283f250a2806293629bcb65c8f18eca472a229bd1 answers_sha256=a1764667a734ed664fc78c8ef0ad9780eef02a2eed26b15996a5a225dfa349bd unknown_commands=0
2026-12-03 15:53:05 UTC  DONE  all conditions hold
2026-12-03 16:02:29 UTC  DONE  all conditions hold
2026-12-03 16:07:21 UTC  DONE  all conditions hold
```
