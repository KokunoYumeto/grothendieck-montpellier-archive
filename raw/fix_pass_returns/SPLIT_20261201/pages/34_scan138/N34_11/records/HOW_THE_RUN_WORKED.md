# How the run worked: N34_11_34_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_11_34_138

Page: cote 34, scan 138. Written by tools/done.py from out/progress.log, 2026-12-01 18:14:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:59:00 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=11
2026-12-01 17:59:29 UTC  CROP  P01 P01_c01.jpg scan_box=547,84,858,167 size=700x187
2026-12-01 17:59:29 UTC  CROP  P01 P01_c02.jpg scan_box=858,79,1348,170 size=700x130
2026-12-01 17:59:30 UTC  CROP  P02 P02_c01.jpg scan_box=519,168,905,250 size=700x149
2026-12-01 17:59:30 UTC  CROP  P04 P04_c01.jpg scan_box=645,334,889,418 size=700x241
2026-12-01 17:59:31 UTC  CROP  P05 P05_c01.jpg scan_box=633,631,891,711 size=700x217
2026-12-01 17:59:31 UTC  CROP  P07 P07_c01.jpg scan_box=795,809,1088,876 size=700x160
2026-12-01 17:59:31 UTC  CROP  P08 P08_c01.jpg scan_box=808,887,1050,973 size=700x249
2026-12-01 17:59:32 UTC  CROP  P09 P09_c01.jpg scan_box=863,1017,1092,1106 size=700x272
2026-12-01 17:59:32 UTC  CROP  P16 P16_c01.jpg scan_box=1408,1423,1633,1490 size=700x208
2026-12-01 17:59:32 UTC  CROP  P16 P16_c02.jpg scan_box=298,1554,412,1611 size=700x350
2026-12-01 17:59:33 UTC  CROP  P21 P21_c01.jpg scan_box=327,1792,865,1866 size=700x96
2026-12-01 18:00:05 UTC  CROP  P01 P01_c03.jpg scan_box=759,88,835,152 size=700x589
2026-12-01 18:00:37 UTC  READINGS  places=9 letters=17 seen_sha256=99bc93f1f563f55830207ca5f5ec4e2651b97c83ec75512eb9aa6d781abb3286
2026-12-01 18:01:22 UTC  APPLY  places=9 changed=3 page_sha256=0cd56deac6d95fb1c33c86598d8826cdaafdb525b00f3ade393ac1c6277df26b answers_sha256=fcde44f6c9219daea16b53f7abfe9f8e0535e9195e5aa050ce05622d05891f42 unknown_commands=0
2026-12-01 18:01:22 UTC  DONE  all conditions hold
2026-12-01 18:14:28 UTC  DONE  all conditions hold
```
