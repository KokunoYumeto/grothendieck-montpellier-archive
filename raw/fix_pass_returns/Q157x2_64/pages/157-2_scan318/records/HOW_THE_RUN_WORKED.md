# How the run worked: Q157x2_64_157-2_318

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_64_157-2_318

Page: cote 157-2, scan 318. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:24 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=32
2026-12-03 15:22:57 UTC  CROP  P03 P03_c01.jpg scan_box=269,282,522,337 size=700x152
2026-12-03 15:22:57 UTC  CROP  P05 P05_c01.jpg scan_box=686,317,945,400 size=700x224
2026-12-03 15:22:58 UTC  CROP  P06 P06_c01.jpg scan_box=1001,399,1104,453 size=700x367
2026-12-03 15:22:58 UTC  CROP  P08 P08_c01.jpg scan_box=610,792,705,900 size=616x700
2026-12-03 15:22:58 UTC  CROP  P09 P09_c01.jpg scan_box=1207,779,1328,853 size=700x428
2026-12-03 15:22:58 UTC  CROP  P10 P10_c01.jpg scan_box=1530,760,1658,840 size=700x438
2026-12-03 15:22:59 UTC  CROP  P12 P12_c01.jpg scan_box=802,1093,931,1159 size=700x358
2026-12-03 15:22:59 UTC  CROP  P12 P12_c02.jpg scan_box=1025,1077,1166,1144 size=700x333
2026-12-03 15:23:00 UTC  CROP  P12 P12_c03.jpg scan_box=1408,1034,1573,1108 size=700x314
2026-12-03 15:23:00 UTC  CROP  P13 P13_c01.jpg scan_box=972,1189,1062,1260 size=700x552
2026-12-03 15:23:01 UTC  CROP  P15 P15_c01.jpg scan_box=1561,1267,1652,1330 size=700x485
2026-12-03 15:23:02 UTC  CROP  P16 P16_c01.jpg scan_box=587,1413,870,1502 size=700x220
2026-12-03 15:23:02 UTC  CROP  P16 P16_c02.jpg scan_box=931,1344,1374,1474 size=700x205
2026-12-03 15:23:03 UTC  CROP  P17 P17_c01.jpg scan_box=1217,1451,1304,1522 size=700x571
2026-12-03 15:23:03 UTC  CROP  P19 P19_c01.jpg scan_box=393,1598,521,1661 size=700x345
2026-12-03 15:23:04 UTC  CROP  P21 P21_c01.jpg scan_box=266,1690,527,1793 size=700x276
2026-12-03 15:23:04 UTC  CROP  P27 P27_c01.jpg scan_box=1095,2044,1419,2139 size=700x205
2026-12-03 15:23:04 UTC  CROP  P28 P28_c01.jpg scan_box=1128,2129,1303,2197 size=700x272
2026-12-03 15:23:04 UTC  CROP  P32 P32_c01.jpg scan_box=461,2276,604,2332 size=700x274
2026-12-03 15:24:54 UTC  READINGS  places=16 letters=16 seen_sha256=0960d3639ab50c041d852a3e7ed1f51c68fb7be7e864230c119e438ff458c30a
2026-12-03 15:26:58 UTC  CROP  X01 X01_c01.jpg scan_box=451,2246,537,2297 size=700x415 on=G04
2026-12-03 15:28:09 UTC  APPLY  places=16 changed=11 page_sha256=969e5b852f729d1e31347b2798042236d7b949db994cb471ebfb7d6b0673ca0f answers_sha256=e8536b1e7f26666b06a7c38137f1a9a4fffb6a0bdd44c7c1788d78015874d33f unknown_commands=0
2026-12-03 15:28:09 UTC  DONE  all conditions hold
```
