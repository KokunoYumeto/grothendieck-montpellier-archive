# How the run worked: Q157x3_46_157-3_228

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_46_157-3_228

Page: cote 157-3, scan 228. Written by tools/done.py from out/progress.log, 2026-12-03 19:11:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:48:33 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=12
2026-12-03 18:49:19 UTC  CROP  P01 P01_c01.jpg scan_box=1352,101,1497,191 size=700x434
2026-12-03 18:49:19 UTC  CROP  P02 P02_c01.jpg scan_box=53,297,671,459 size=700x183
2026-12-03 18:49:19 UTC  CROP  P03 P03_c01.jpg scan_box=257,901,492,1011 size=700x328
2026-12-03 18:49:19 UTC  CROP  P06 P06_c01.jpg scan_box=512,1724,695,1802 size=700x298
2026-12-03 18:49:19 UTC  CROP  P07 P07_c01.jpg scan_box=272,1978,650,2095 size=700x217
2026-12-03 18:49:19 UTC  CROP  P08 P08_c01.jpg scan_box=623,1982,708,2059 size=700x634
2026-12-03 18:49:20 UTC  CROP  P10 P10_c01.jpg scan_box=308,2157,454,2242 size=700x408
2026-12-03 18:49:20 UTC  CROP  P12 P12_c01.jpg scan_box=892,2238,978,2322 size=700x684
2026-12-03 18:50:13 UTC  READINGS  places=8 letters=8 seen_sha256=a7f986a32f90201a21710c7ac9b5192684261f7506b53b52d72b7443cc9a52a5
2026-12-03 18:52:15 UTC  CROP  X01 X01_c01.jpg scan_box=1143,1210,1289,1287 size=700x369 on=G03
2026-12-03 18:52:16 UTC  CROP  X02 X02_c01.jpg scan_box=1279,914,1581,999 size=700x197 on=G02
2026-12-03 18:53:05 UTC  APPLY  places=8 changed=5 page_sha256=d28e2e5cc32d0e8423d7713bb2cac898bf9bf4a570f23b3582a502e2e9a05575 answers_sha256=e6bcced31a09dbef8366c3be17544742b38a313787b271a85adb16d9ee577138 unknown_commands=0
2026-12-03 18:53:05 UTC  DONE  all conditions hold
2026-12-03 19:11:44 UTC  DONE  all conditions hold
```
