# How the run worked: Q157x1_45_157-1_230

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_45_157-1_230

Page: cote 157-1, scan 230. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:56 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=24
2026-12-03 15:46:56 UTC  CROP  P01 P01_c01.jpg scan_box=400,40,615,161 size=700x394
2026-12-03 15:46:56 UTC  CROP  P01 P01_c02.jpg scan_box=1370,142,1594,253 size=700x347
2026-12-03 15:46:56 UTC  CROP  P04 P04_c01.jpg scan_box=1083,365,1220,433 size=700x347
2026-12-03 15:46:56 UTC  CROP  P09 P09_c01.jpg scan_box=1266,749,1420,848 size=700x450
2026-12-03 15:46:57 UTC  CROP  P11 P11_c01.jpg scan_box=860,1210,1307,1342 size=700x207
2026-12-03 15:46:57 UTC  CROP  P11 P11_c02.jpg scan_box=1326,1164,1669,1446 size=700x576
2026-12-03 15:46:57 UTC  CROP  P13 P13_c01.jpg scan_box=1046,1616,1305,1702 size=700x232
2026-12-03 15:46:57 UTC  CROP  P16 P16_c01.jpg scan_box=251,1995,496,2089 size=700x269 on=G06
2026-12-03 15:46:58 UTC  CROP  P20 P20_c01.jpg scan_box=252,2085,610,2169 size=700x164
2026-12-03 15:46:58 UTC  CROP  P22 P22_c01.jpg scan_box=255,2111,707,2205 size=700x146
2026-12-03 15:46:58 UTC  CROP  P25 P25_c01.jpg scan_box=19,368,222,483 size=700x397
2026-12-03 15:46:58 UTC  CROP  P26 P26_c01.jpg scan_box=271,136,756,257 size=700x175 on=G01
2026-12-03 15:46:59 UTC  CROP  P26 P26_c02.jpg scan_box=276,232,795,346 size=700x154 on=G01
2026-12-03 15:49:35 UTC  READINGS  places=10 letters=10 seen_sha256=69f508ef4e0ccf62eef53ff26e2b381f55ec42f57f67022836958f994efc4ad5
2026-12-03 15:52:49 UTC  CROP-REFUSED  P09 used=13 cap=13
2026-12-03 15:59:03 UTC  APPLY  places=10 changed=8 page_sha256=40f789ec0862baa9f6f89a88b9838a19ab3b8cd7524898d87e5eccbd8dc03f67 answers_sha256=ae352b791526cbc54688d408a69912e367758293b70718f80156b850574dc093 unknown_commands=0
2026-12-03 15:59:03 UTC  DONE  all conditions hold
2026-12-03 16:04:13 UTC  DONE  all conditions hold
```
