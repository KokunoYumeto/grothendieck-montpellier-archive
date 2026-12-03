# How the run worked: Q157x5_76_157-5_381

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_76_157-5_381

Page: cote 157-5, scan 381. Written by tools/done.py from out/progress.log, 2026-12-03 19:03:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:58:39 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=17
2026-12-03 18:59:19 UTC  CROP  P03 P03_c01.jpg scan_box=655,334,974,455 size=700x266
2026-12-03 18:59:19 UTC  CROP  P06 P06_c01.jpg scan_box=977,567,1122,713 size=695x700
2026-12-03 18:59:19 UTC  CROP  P11 P11_c01.jpg scan_box=248,1048,379,1157 size=700x582
2026-12-03 18:59:19 UTC  CROP  P13 P13_c01.jpg scan_box=244,1979,695,2129 size=700x233
2026-12-03 18:59:19 UTC  CROP  P15 P15_c01.jpg scan_box=266,2205,661,2307 size=700x181
2026-12-03 18:59:19 UTC  CROP  P16 P16_c01.jpg scan_box=1151,2124,1410,2244 size=700x324
2026-12-03 19:00:24 UTC  READINGS  places=6 letters=6 seen_sha256=bb7172723d81b5b45fd4f1d875a88d38a0a16c047d7f56f76a7c7be39ce8eeff
2026-12-03 19:01:28 UTC  CROP  P11 P11_c02.jpg scan_box=1257,1898,1340,1973 size=700x633 on=G03
2026-12-03 19:01:28 UTC  CROP  X01 X01_c01.jpg scan_box=404,737,593,813 size=700x281 on=G01
2026-12-03 19:01:28 UTC  CROP  X02 X02_c01.jpg scan_box=408,1237,618,1326 size=700x297 on=G02
2026-12-03 19:01:28 UTC  CROP  X03 X03_c01.jpg scan_box=742,1088,850,1186 size=700x635 on=G02
2026-12-03 19:01:28 UTC  CROP  X04 X04_c01.jpg scan_box=704,1974,987,2080 size=700x262 on=G03
2026-12-03 19:03:11 UTC  APPLY  places=6 changed=6 page_sha256=bc5289ba40880cd23d998949937bd08cbbd57625ddec3302056b698a2edf857a answers_sha256=abef24e0e4a5f386b29db70698f00692d4b63265f356e1f36534d39a83ed34dd unknown_commands=0
2026-12-03 19:03:11 UTC  DONE  all conditions hold
```
