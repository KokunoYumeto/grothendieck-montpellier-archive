# How the run worked: Q157x2_71_157-2_356

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_71_157-2_356

Page: cote 157-2, scan 356. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:49 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=20
2026-12-03 15:51:04 UTC  CROP  P06 P06_c01.jpg scan_box=583,658,812,728 size=700x214
2026-12-03 15:51:04 UTC  CROP  P10 P10_c01.jpg scan_box=709,1273,1330,1386 size=700x127
2026-12-03 15:51:05 UTC  CROP  P11 P11_c01.jpg scan_box=675,1364,1003,1435 size=700x152
2026-12-03 15:51:05 UTC  CROP  P12 P12_c01.jpg scan_box=1045,1348,1307,1423 size=700x200
2026-12-03 15:51:06 UTC  CROP  P14 P14_c01.jpg scan_box=708,1408,953,1494 size=700x246
2026-12-03 15:51:06 UTC  CROP  P17 P17_c01.jpg scan_box=282,1802,687,1913 size=700x192
2026-12-03 15:51:07 UTC  CROP  P18 P18_c01.jpg scan_box=287,1897,971,2017 size=700x123
2026-12-03 15:51:07 UTC  CROP  P18 P18_c02.jpg scan_box=1146,1872,1657,2005 size=700x182
2026-12-03 15:51:08 UTC  CROP  P19 P19_c01.jpg scan_box=507,2097,891,2201 size=700x190
2026-12-03 15:51:08 UTC  CROP  P19 P19_c02.jpg scan_box=919,2059,1661,2188 size=700x122
2026-12-03 15:51:09 UTC  CROP  P20 P20_c01.jpg scan_box=768,2172,1173,2251 size=700x137
2026-12-03 15:51:10 UTC  CROP  X01 X01_c01.jpg scan_box=1213,948,1307,1013 size=700x484 on=G03
2026-12-03 15:51:11 UTC  CROP  X02 X02_c01.jpg scan_box=942,478,1037,554 size=700x560 on=G01
2026-12-03 15:52:30 UTC  READINGS  places=9 letters=9 seen_sha256=1ba2b55658f38c100e427a3ec468009ade85c3edbc69965434571a1769d10b41
2026-12-03 15:55:00 UTC  APPLY  places=9 changed=7 page_sha256=053e42fb51171831fae7904b00874199c06c7a39f09b96fe885ad56acc224a18 answers_sha256=b4f6c86d29f46a4230d3870cdda67e161ee529be72e42aec72baa35cca7a87d2 unknown_commands=0
2026-12-03 15:55:00 UTC  DONE  all conditions hold
2026-12-03 16:00:30 UTC  APPLY  places=9 changed=6 page_sha256=a89dc94249a1d2d28532bb670e90020a3e19a2d310b73a0bd06d210bac443fe9 answers_sha256=b4f6c86d29f46a4230d3870cdda67e161ee529be72e42aec72baa35cca7a87d2 unknown_commands=0
2026-12-03 16:00:30 UTC  DONE  all conditions hold
2026-12-03 16:03:15 UTC  DONE  all conditions hold
```
