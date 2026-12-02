# How the run worked: P79_19_79_214

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_19_79_214

Page: cote 79, scan 214. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:07 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-01 18:42:32 UTC  CROP  P01 P01_c01.jpg scan_box=888,90,1226,166 size=700x157
2026-12-01 18:42:32 UTC  CROP  P02 P02_c01.jpg scan_box=730,297,945,380 size=700x270
2026-12-01 18:42:33 UTC  CROP  P02 P02_c02.jpg scan_box=870,370,1077,442 size=700x243
2026-12-01 18:42:33 UTC  CROP  P02 P02_c03.jpg scan_box=1077,520,1357,656 size=700x340
2026-12-01 18:42:34 UTC  CROP  P03 P03_c01.jpg scan_box=253,788,813,890 size=700x128
2026-12-01 18:42:34 UTC  CROP  P04 P04_c01.jpg scan_box=584,814,965,916 size=700x187
2026-12-01 18:42:35 UTC  CROP  P04 P04_c02.jpg scan_box=680,903,1144,1018 size=700x173
2026-12-01 18:42:36 UTC  CROP  P04 P04_c03.jpg scan_box=1266,1111,1473,1233 size=700x413
2026-12-01 18:42:37 UTC  CROP  P05 P05_c01.jpg scan_box=575,1279,844,1376 size=700x252
2026-12-01 18:42:37 UTC  CROP  P06 P06_c01.jpg scan_box=1203,1237,1361,1324 size=700x385
2026-12-01 18:42:38 UTC  CROP  P08 P08_c01.jpg scan_box=824,1491,1177,1607 size=700x230
2026-12-01 18:42:38 UTC  CROP  P12 P12_c01.jpg scan_box=1349,1671,1580,1767 size=700x291
2026-12-01 18:42:39 UTC  CROP  P13 P13_c01.jpg scan_box=628,1818,958,1903 size=700x180
2026-12-01 18:42:39 UTC  CROP  P15 P15_c01.jpg scan_box=1299,1897,1664,1976 size=700x152
2026-12-01 18:42:39 UTC  CROP  P16 P16_c01.jpg scan_box=369,2105,659,2220 size=700x278
2026-12-01 18:42:40 UTC  CROP  P17 P17_c01.jpg scan_box=1003,2029,1395,2152 size=700x220
2026-12-01 18:42:49 UTC  CROP  P19 P19_c01.jpg scan_box=11,533,426,1015 size=603x700 on=page.jpg
2026-12-02 08:04:13 UTC  READINGS  places=14 letters=28 seen_sha256=cf7d083b273b8fe8d1782099e9e7f13380ae1c278a4b669a8ad0779b69fbb405
2026-12-02 08:05:29 UTC  APPLY  places=14 changed=3 page_sha256=85a17ae4c9ac9cbf8cd52a618ddd6fcd92318aea35d54febdb1f26cc0c4cb04d answers_sha256=40335a6ab5dc8833b8628bdc4337d9e2549f755ec47089ca57b54a35ed29e10a unknown_commands=0
2026-12-02 08:05:29 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:06:24 UTC  CROP-REFUSED  P20 used=17 cap=17
2026-12-02 08:07:06 UTC  APPLY  places=14 changed=3 page_sha256=85a17ae4c9ac9cbf8cd52a618ddd6fcd92318aea35d54febdb1f26cc0c4cb04d answers_sha256=4d27df5bfc639a6c8fad6d853be0b8eac609f0cda1ec073e23e498a82d34a0cd unknown_commands=0
2026-12-02 08:07:06 UTC  DONE  all conditions hold
2026-12-02 08:28:40 UTC  DONE  all conditions hold
```
