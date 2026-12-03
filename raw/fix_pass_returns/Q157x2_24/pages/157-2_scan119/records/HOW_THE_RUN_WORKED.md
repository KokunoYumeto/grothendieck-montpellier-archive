# How the run worked: Q157x2_24_157-2_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_24_157-2_119

Page: cote 157-2, scan 119. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:12 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-03 15:49:28 UTC  CROP  P01 P01_c01.jpg scan_box=643,205,706,295 size=490x700 on=G01
2026-12-03 15:49:28 UTC  CROP  P03 P03_c01.jpg scan_box=525,403,615,520 size=538x700 on=G01
2026-12-03 15:49:29 UTC  CROP  P04 P04_c01.jpg scan_box=889,422,1100,514 size=700x305 on=G01
2026-12-03 15:49:29 UTC  CROP  P05 P05_c01.jpg scan_box=1074,448,1587,598 size=700x205 on=G01
2026-12-03 15:49:29 UTC  CROP  P06 P06_c01.jpg scan_box=263,765,357,849 size=700x626 on=G01
2026-12-03 15:49:29 UTC  CROP  P07 P07_c01.jpg scan_box=1056,628,1219,756 size=700x550 on=G02
2026-12-03 15:49:30 UTC  CROP  P07 P07_c02.jpg scan_box=715,710,1123,803 size=700x160 on=G02
2026-12-03 15:49:30 UTC  CROP  P08 P08_c01.jpg scan_box=1280,795,1444,858 size=700x269 on=G02
2026-12-03 15:49:30 UTC  CROP  P09 P09_c01.jpg scan_box=744,1012,920,1114 size=700x406 on=G02
2026-12-03 15:49:31 UTC  CROP  P11 P11_c01.jpg scan_box=1343,1202,1458,1268 size=700x402 on=G02
2026-12-03 15:49:31 UTC  CROP  P16 P16_c01.jpg scan_box=283,1598,668,1696 size=700x178 on=G03
2026-12-03 15:49:32 UTC  CROP  P17 P17_c01.jpg scan_box=1476,1481,1669,1552 size=700x258 on=G03
2026-12-03 15:50:42 UTC  READINGS  places=11 letters=11 seen_sha256=74c4396b30a6ab281fef5ca0600fddb2377923a4b7dc3f3b0ad0c71090d10d97
2026-12-03 15:52:30 UTC  APPLY  places=11 changed=9 page_sha256=0995798b35ad549d2e9b0e17d240f6c2d93e72d985f87e03f08b6e09356b4357 answers_sha256=dc1a52f1315fba01acb9ebb9f1868dbb62cd37af20c153cbeb09f81d22c468f3 unknown_commands=0
2026-12-03 15:52:30 UTC  DONE  all conditions hold
```
