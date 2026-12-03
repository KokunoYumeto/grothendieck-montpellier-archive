# How the run worked: Q157x3_16_157-3_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_16_157-3_077

Page: cote 157-3, scan 77. Written by tools/done.py from out/progress.log, 2026-12-03 18:17:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:11:55 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=23
2026-12-03 18:12:44 UTC  CROP  P01 P01_c01.jpg scan_box=1146,73,1302,154 size=700x363
2026-12-03 18:12:44 UTC  CROP  P02 P02_c01.jpg scan_box=340,371,612,450 size=700x203
2026-12-03 18:12:45 UTC  CROP  P04 P04_c01.jpg scan_box=1065,710,1225,817 size=700x468
2026-12-03 18:12:45 UTC  CROP  P06 P06_c01.jpg scan_box=689,1281,1058,1389 size=700x205
2026-12-03 18:12:45 UTC  CROP  P08 P08_c01.jpg scan_box=265,1539,765,1694 size=700x217
2026-12-03 18:12:45 UTC  CROP  P10 P10_c01.jpg scan_box=696,1815,779,1896 size=700x683
2026-12-03 18:12:45 UTC  CROP  P20 P20_c01.jpg scan_box=1123,2131,1353,2204 size=700x222
2026-12-03 18:12:45 UTC  CROP  P23 P23_c01.jpg scan_box=1401,2183,1505,2252 size=700x464
2026-12-03 18:12:46 UTC  CROP  X01 X01_c01.jpg scan_box=779,1589,933,1667 size=700x355 on=G03
2026-12-03 18:13:51 UTC  READINGS  places=8 letters=8 seen_sha256=5eafa585017f86c97905a9bd267cb79cdb80a2a306a7b6bada657a210446449e
2026-12-03 18:15:14 UTC  CROP  P06 P06_c02.jpg scan_box=276,1350,361,1417 size=700x552
2026-12-03 18:17:27 UTC  APPLY  places=8 changed=7 page_sha256=d1e49ebf710cef6e561aa6659fb2af6c21a16310e8b01e902515af08502e92b5 answers_sha256=cf360c6475883542e90c2ec70d444e7c50b22aed5f027de7f064e79137273886 unknown_commands=0
2026-12-03 18:17:27 UTC  DONE  all conditions hold
```
