# How the run worked: Q157x3_28_157-3_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_28_157-3_139

Page: cote 157-3, scan 139. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:51 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=20
2026-12-03 20:41:59 UTC  CROP  P02 P02_c01.jpg scan_box=197,276,317,374 size=700x572
2026-12-03 20:41:59 UTC  CROP  P04 P04_c01.jpg scan_box=706,419,1166,534 size=700x175
2026-12-03 20:41:59 UTC  CROP  P05 P05_c01.jpg scan_box=225,562,469,668 size=700x304
2026-12-03 20:41:59 UTC  CROP  P08 P08_c01.jpg scan_box=627,716,1040,813 size=700x164
2026-12-03 20:41:59 UTC  CROP  P08 P08_c02.jpg scan_box=1058,696,1460,810 size=700x199
2026-12-03 20:41:59 UTC  CROP  P16 P16_c01.jpg scan_box=1413,1841,1604,1946 size=700x385
2026-12-03 20:41:59 UTC  CROP  P17 P17_c01.jpg scan_box=484,2064,770,2171 size=700x262
2026-12-03 20:41:59 UTC  CROP  P20 P20_c01.jpg scan_box=1343,2095,1549,2225 size=700x442
2026-12-03 20:41:59 UTC  CROP  X01 X01_c01.jpg scan_box=1075,1240,1466,1360 size=700x215 on=G03
2026-12-03 20:41:59 UTC  CROP  X02 X02_c01.jpg scan_box=1140,1360,1499,1469 size=700x213 on=G03
2026-12-03 20:41:59 UTC  CROP  P09 P09_c01.jpg scan_box=645,846,1075,985 size=700x226 on=G02
2026-12-03 20:42:10 UTC  READINGS  places=7 letters=7 seen_sha256=f5db0f5f19e288272e6ffa69be48883b2a922c026ccaf1772d7bcab7294b30a7
2026-12-03 20:42:54 UTC  APPLY  places=7 changed=8 page_sha256=95876dd1265dbfb50ff2eee4792d6bc8540d8763d57de909099137cbbbae46a8 answers_sha256=ca1f09fc29be7504d4c971949bc14219770f49f23e5436f294c45d8b7af502f8 unknown_commands=0
2026-12-03 20:42:54 UTC  DONE  all conditions hold
2026-12-03 20:44:38 UTC  DONE  all conditions hold
```
