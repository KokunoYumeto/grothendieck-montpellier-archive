# How the run worked: Q157x5_17_157-5_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_17_157-5_089

Page: cote 157-5, scan 89. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:27 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=25
2026-12-03 16:01:43 UTC  CROP  P01 P01_c01.jpg scan_box=728,127,1187,267 size=700x214
2026-12-03 16:01:43 UTC  CROP  P01 P01_c02.jpg scan_box=1196,75,1650,166 size=700x140
2026-12-03 16:01:43 UTC  CROP  P02 P02_c01.jpg scan_box=421,277,657,373 size=700x285
2026-12-03 16:01:43 UTC  CROP  P06 P06_c01.jpg scan_box=314,502,650,591 size=700x185
2026-12-03 16:01:44 UTC  CROP  P09 P09_c01.jpg scan_box=471,712,714,817 size=700x302
2026-12-03 16:01:44 UTC  CROP  P11 P11_c01.jpg scan_box=895,997,1054,1098 size=700x445
2026-12-03 16:01:44 UTC  CROP  P12 P12_c01.jpg scan_box=947,1067,1279,1191 size=700x261
2026-12-03 16:01:44 UTC  CROP  P22 P22_c01.jpg scan_box=274,2208,557,2292 size=700x208
2026-12-03 16:01:45 UTC  CROP  P23 P23_c01.jpg scan_box=1083,2140,1275,2230 size=700x328
2026-12-03 16:01:45 UTC  CROP  P23 P23_c02.jpg scan_box=1319,2135,1383,2215 size=560x700
2026-12-03 16:01:45 UTC  CROP  P24 P24_c01.jpg scan_box=1399,2129,1586,2222 size=700x348
2026-12-03 16:01:45 UTC  CROP  P24 P24_c02.jpg scan_box=1583,2138,1681,2221 size=700x593
2026-12-03 16:03:22 UTC  READINGS  places=9 letters=9 seen_sha256=55306ed210ea4e9c642385ff1a033fb7be388304791d0871b34b1e740f0cf2e2
2026-12-03 16:04:48 UTC  CROP  P02 P02_c02.jpg scan_box=421,288,516,368 size=700x589
2026-12-03 16:04:49 UTC  CROP  X01 X01_c01.jpg scan_box=229,641,716,754 size=700x162 on=G01
2026-12-03 16:07:46 UTC  APPLY  places=9 changed=8 page_sha256=69667681ed506b8a8abcd82fff822563b4488f529f68cae68634db6c7aea6b38 answers_sha256=b47bc5a23f3e0462cdb5dca421732dfe1b8f2c88e9974ccbb77dbf66721ede48 unknown_commands=0
2026-12-03 16:07:46 UTC  DONE  all conditions hold
2026-12-03 16:08:17 UTC  DONE  all conditions hold
```
