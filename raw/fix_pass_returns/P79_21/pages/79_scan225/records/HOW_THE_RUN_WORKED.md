# How the run worked: P79_21_79_225

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_21_79_225

Page: cote 79, scan 225. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:06:01 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=16
2026-12-02 08:06:57 UTC  CROP  P02 P02_c01.jpg scan_box=443,223,673,305 size=700x250
2026-12-02 08:06:57 UTC  CROP  P02 P02_c02.jpg scan_box=1549,228,1667,382 size=536x700
2026-12-02 08:06:57 UTC  CROP  P03 P03_c01.jpg scan_box=423,489,741,571 size=700x181
2026-12-02 08:06:57 UTC  CROP  P04 P04_c01.jpg scan_box=1148,474,1265,567 size=700x556
2026-12-02 08:06:57 UTC  CROP  P05 P05_c01.jpg scan_box=396,616,572,698 size=700x326
2026-12-02 08:06:57 UTC  CROP  P05 P05_c02.jpg scan_box=1194,794,1615,962 size=700x279
2026-12-02 08:06:57 UTC  CROP  P06 P06_c01.jpg scan_box=584,1158,847,1251 size=700x248
2026-12-02 08:06:58 UTC  CROP  P06 P06_c02.jpg scan_box=945,1099,1344,1240 size=700x247
2026-12-02 08:06:58 UTC  CROP  P06 P06_c03.jpg scan_box=1372,1096,1660,1300 size=700x496
2026-12-02 08:06:58 UTC  CROP  P07 P07_c01.jpg scan_box=281,1296,495,1376 size=700x262
2026-12-02 08:06:58 UTC  CROP  P08 P08_c01.jpg scan_box=752,1402,1062,1518 size=700x262
2026-12-02 08:06:58 UTC  CROP  P10 P10_c01.jpg scan_box=1312,1528,1488,1617 size=700x354
2026-12-02 08:06:58 UTC  CROP  P10 P10_c02.jpg scan_box=756,1573,992,1694 size=700x359
2026-12-02 08:06:58 UTC  CROP  P10 P10_c03.jpg scan_box=1256,1721,1496,1872 size=700x440
2026-12-02 08:06:59 UTC  CROP  P11 P11_c01.jpg scan_box=336,1972,564,2054 size=700x252
2026-12-02 08:06:59 UTC  CROP  P12 P12_c01.jpg scan_box=1396,1902,1592,2029 size=700x454
2026-12-02 08:06:59 UTC  CROP  P13 P13_c01.jpg scan_box=336,2037,692,2145 size=700x212
2026-12-02 08:06:59 UTC  CROP  P14 P14_c01.jpg scan_box=531,2111,880,2232 size=700x243
2026-12-02 08:06:59 UTC  CROP  P14 P14_c02.jpg scan_box=1069,2085,1361,2221 size=700x326
2026-12-02 08:06:59 UTC  CROP  P15 P15_c01.jpg scan_box=355,2212,748,2289 size=700x137
2026-12-02 08:08:02 UTC  CROP  P01 P01_c01.jpg scan_box=401,61,703,140 size=700x183
2026-12-02 08:08:03 UTC  CROP  P09 P09_c01.jpg scan_box=1107,1342,1425,1423 size=700x178 on=G04
2026-12-02 08:09:18 UTC  READINGS  places=15 letters=30 seen_sha256=f297f30e521adcb47b39cc40d290b82f3bef79874f0269acdc4a642c5c414cdc
2026-12-02 08:11:49 UTC  APPLY  places=15 changed=8 page_sha256=7f2b44b4eeddd8222e1fd763f5ac0a01f04c25c3b362f788ddd7bdb536de1f57 answers_sha256=4b9432238661d9fc07196f89581ee4a21b75bb8ada1bba3dcc29f7534ce042b1 unknown_commands=0
2026-12-02 08:11:49 UTC  DONE  all conditions hold
2026-12-02 08:28:36 UTC  APPLY  places=15 changed=8 page_sha256=b8d94ec61ee69955a8e5492bbeea8c7a6f73d4598bcb02af788242d327cabc30 answers_sha256=1fce76435289c20de84cbc799fea9e07455d63067ea252c84bc6d3733c63499e unknown_commands=0
2026-12-02 08:28:36 UTC  DONE  all conditions hold
2026-12-02 08:30:20 UTC  APPLY  places=15 changed=8 page_sha256=b8d94ec61ee69955a8e5492bbeea8c7a6f73d4598bcb02af788242d327cabc30 answers_sha256=64de786fa843fabcbffa3eb3e6700bec96076b8dc9071714cde80e7da4dd8857 unknown_commands=0
2026-12-02 08:30:20 UTC  DONE  all conditions hold
2026-12-02 08:34:03 UTC  DONE  all conditions hold
```
