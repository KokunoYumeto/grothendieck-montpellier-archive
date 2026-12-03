# How the run worked: Q157x5_76_157-5_383

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_76_157-5_383

Page: cote 157-5, scan 383. Written by tools/done.py from out/progress.log, 2026-12-03 19:20:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:09:44 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=18
2026-12-03 19:10:32 UTC  CROP  P01 P01_c01.jpg scan_box=602,185,1063,288 size=700x156
2026-12-03 19:10:32 UTC  CROP  P04 P04_c01.jpg scan_box=419,469,967,588 size=700x152
2026-12-03 19:10:32 UTC  CROP  P08 P08_c01.jpg scan_box=547,835,768,929 size=700x298
2026-12-03 19:10:32 UTC  CROP  P08 P08_c02.jpg scan_box=906,788,1253,889 size=700x204
2026-12-03 19:10:32 UTC  CROP  P13 P13_c01.jpg scan_box=1154,1371,1588,1500 size=700x208
2026-12-03 19:10:32 UTC  CROP  P15 P15_c01.jpg scan_box=1431,1654,1658,1736 size=700x253
2026-12-03 19:10:33 UTC  CROP  P16 P16_c01.jpg scan_box=241,1964,623,2070 size=700x194
2026-12-03 19:10:33 UTC  CROP  P17 P17_c01.jpg scan_box=262,2106,454,2195 size=700x324
2026-12-03 19:10:33 UTC  CROP  P17 P17_c02.jpg scan_box=629,2065,1021,2179 size=700x204
2026-12-03 19:10:33 UTC  CROP  P18 P18_c01.jpg scan_box=649,2229,1047,2371 size=700x250
2026-12-03 19:11:32 UTC  READINGS  places=8 letters=8 seen_sha256=5d2e65160c2be76efa62f93a6445bbb3e92eb041ffce96e84ce1f7563e8cb883
2026-12-03 19:12:59 UTC  CROP  X01 X01_c01.jpg scan_box=802,284,963,373 size=700x387 on=G01
2026-12-03 19:12:59 UTC  CROP  P13 P13_c02.jpg scan_box=1106,1375,1319,1474 size=700x325
2026-12-03 19:14:21 UTC  APPLY  places=8 changed=6 page_sha256=2d4daa8b922f7c5f7e3173b1f27bc533ed565475ba89be0f80d620253c4dd288 answers_sha256=6f8bde93814c1ec72d7d27edcc80736009e5169e79b7f5f9142439476aa90b7a unknown_commands=0
2026-12-03 19:14:22 UTC  DONE  all conditions hold
2026-12-03 19:20:31 UTC  DONE  all conditions hold
```
