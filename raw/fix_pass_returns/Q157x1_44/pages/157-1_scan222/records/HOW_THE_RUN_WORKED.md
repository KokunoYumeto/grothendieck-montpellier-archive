# How the run worked: Q157x1_44_157-1_222

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_44_157-1_222

Page: cote 157-1, scan 222. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 1 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:30 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=20
2026-12-03 15:48:34 UTC  CROP  P01 P01_c01.jpg scan_box=1023,98,1136,169 size=700x440
2026-12-03 15:48:34 UTC  CROP  P04 P04_c01.jpg scan_box=223,396,314,483 size=700x669
2026-12-03 15:48:34 UTC  CROP  P06 P06_c01.jpg scan_box=1234,669,1452,776 size=700x344
2026-12-03 15:48:34 UTC  CROP  P07 P07_c01.jpg scan_box=485,908,794,1006 size=700x222
2026-12-03 15:48:35 UTC  CROP  P07 P07_c02.jpg scan_box=1296,864,1429,964 size=700x526
2026-12-03 15:48:35 UTC  CROP  P07 P07_c03.jpg scan_box=527,998,993,1142 size=700x216
2026-12-03 15:48:35 UTC  CROP  P14 P14_c01.jpg scan_box=591,1650,868,1821 size=700x432
2026-12-03 15:48:35 UTC  CROP  P14 P14_c02.jpg scan_box=963,1636,1191,1806 size=700x522
2026-12-03 15:48:35 UTC  CROP  P18 P18_c01.jpg scan_box=263,2190,411,2268 size=700x369
2026-12-03 15:49:45 UTC  READINGS  places=6 letters=6 seen_sha256=70bf3c134e4e3376495e933d0ba814de1cdfbdf38f8769f21e77f5a070410479
2026-12-03 15:51:12 UTC  CROP  X01 X01_c01.jpg scan_box=489,530,604,624 size=700x572 on=G01
2026-12-03 15:51:12 UTC  CROP  X02 X02_c01.jpg scan_box=739,722,849,784 size=700x395 on=G02
2026-12-03 15:51:13 UTC  CROP  X03 X03_c01.jpg scan_box=841,1378,1041,1471 size=700x326 on=G03
2026-12-03 15:51:13 UTC  CROP  X04 X04_c01.jpg scan_box=1340,1365,1411,1429 size=700x631 on=G03
2026-12-03 15:51:13 UTC  CROP  X05 X05_c01.jpg scan_box=267,2056,376,2135 size=700x507 on=G04
2026-12-03 15:51:14 UTC  CROP  X06 X06_c01.jpg scan_box=888,2119,975,2183 size=700x515 on=G04
2026-12-03 15:51:14 UTC  CROP-REFUSED  P01 used=15 cap=9
2026-12-03 15:53:06 UTC  APPLY  places=6 changed=12 page_sha256=89e6974d6bc26bd4e85496b4edbdb7c83ab90bbab3596a52796f8d7f209378d7 answers_sha256=ccd597cbf9f75b15f2019d50733220bf32f44b06a724689357b7f6c0116a7056 unknown_commands=0
2026-12-03 15:53:07 UTC  DONE  all conditions hold
```
