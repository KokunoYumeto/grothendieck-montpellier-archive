# How the run worked: Q157x2_53_157-2_263

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_53_157-2_263

Page: cote 157-2, scan 263. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:12 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=22
2026-12-03 15:43:58 UTC  CROP  P01 P01_c01.jpg scan_box=1012,66,1373,155 size=700x173
2026-12-03 15:43:59 UTC  CROP  P02 P02_c01.jpg scan_box=339,287,667,381 size=700x201
2026-12-03 15:43:59 UTC  CROP  P13 P13_c01.jpg scan_box=599,1238,751,1331 size=700x428
2026-12-03 15:44:00 UTC  CROP  P18 P18_c01.jpg scan_box=465,2055,712,2155 size=700x283
2026-12-03 15:44:01 UTC  CROP  P19 P19_c01.jpg scan_box=592,2130,1026,2216 size=700x139
2026-12-03 15:44:01 UTC  CROP  P21 P21_c01.jpg scan_box=753,2254,831,2323 size=700x619
2026-12-03 15:44:02 UTC  CROP  P22 P22_c01.jpg scan_box=1174,2250,1264,2315 size=700x506
2026-12-03 15:46:00 UTC  READINGS  places=7 letters=7 seen_sha256=f6b8e335dc6081005e7fcfda0328b2e117f3a5bd3c03339838560a0d88a9c279
2026-12-03 15:47:30 UTC  CROP  P02 P02_c02.jpg scan_box=1281,187,1665,292 size=700x191 on=page.jpg
2026-12-03 15:47:31 UTC  CROP  P16 P16_c01.jpg scan_box=1003,1798,1282,1874 size=700x191 on=G05
2026-12-03 15:47:31 UTC  CROP  X01 X01_c01.jpg scan_box=919,521,1000,574 size=700x458 on=G02
2026-12-03 15:47:32 UTC  CROP  X02 X02_c01.jpg scan_box=1336,759,1422,813 size=700x440 on=G03
2026-12-03 15:47:32 UTC  CROP  X03 X03_c01.jpg scan_box=331,901,400,957 size=700x568 on=G03
2026-12-03 15:49:03 UTC  APPLY  places=7 changed=7 page_sha256=a0318648606fc2fdebd7097cdf4e4dee1ea204d4b4590c57fb2887ab5d5c484a answers_sha256=520d990edcf06d872c5c96f031d83b8c148c7b68cbdc9d2f5004d67056ca8a17 unknown_commands=0
2026-12-03 15:49:03 UTC  DONE  all conditions hold
```
