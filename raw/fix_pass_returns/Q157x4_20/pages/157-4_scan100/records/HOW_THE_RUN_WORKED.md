# How the run worked: Q157x4_20_157-4_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_20_157-4_100

Page: cote 157-4, scan 100. Written by tools/done.py from out/progress.log, 2026-12-03 16:28:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: X02 (none (G02 x0.62)).

## The log

```
2026-12-03 16:00:18 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=23
2026-12-03 16:00:51 UTC  CROP  P03 P03_c01.jpg scan_box=518,453,716,534 size=700x286
2026-12-03 16:00:52 UTC  CROP  P04 P04_c01.jpg scan_box=883,348,1256,509 size=700x302
2026-12-03 16:00:53 UTC  CROP  P05 P05_c01.jpg scan_box=1290,342,1639,547 size=700x411
2026-12-03 16:00:53 UTC  CROP  P06 P06_c01.jpg scan_box=695,464,1301,600 size=700x157
2026-12-03 16:00:54 UTC  CROP  P07 P07_c01.jpg scan_box=764,612,934,695 size=700x342
2026-12-03 16:00:55 UTC  CROP  P14 P14_c01.jpg scan_box=503,884,754,980 size=700x268
2026-12-03 16:00:56 UTC  CROP  P18 P18_c01.jpg scan_box=1372,1041,1493,1114 size=700x422
2026-12-03 16:00:57 UTC  CROP  P21 P21_c01.jpg scan_box=396,1673,626,1751 size=700x237
2026-12-03 16:00:57 UTC  CROP  P24 P24_c01.jpg scan_box=31,283,377,857 size=422x700 on=G01
2026-12-03 16:00:58 UTC  CROP  P20 P20_c01.jpg scan_box=589,1485,992,1592 size=700x186 on=G03
2026-12-03 16:01:23 UTC  CROP  P06 P06_c02.jpg scan_box=1109,473,1650,615 size=700x184
2026-12-03 16:02:17 UTC  READINGS  places=9 letters=9 seen_sha256=29e046e20e504aa6b0d2c5ee436718fba4d5329edf925eb249d45889a6b86e31
2026-12-03 16:04:45 UTC  APPLY  places=9 changed=9 page_sha256=c9f69ac1b08c34fcc251b26b0ce14e23956322f07d05c1cfb79eb89a5547167f answers_sha256=5808ee0f19adef8fb2cdc153451403e77fe560f560ff5b651b3a2c5d60378d26 unknown_commands=0
2026-12-03 16:04:46 UTC  DONE  all conditions hold
2026-12-03 16:28:14 UTC  DONE  all conditions hold
```
