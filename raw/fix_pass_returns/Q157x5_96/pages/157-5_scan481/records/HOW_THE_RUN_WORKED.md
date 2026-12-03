# How the run worked: Q157x5_96_157-5_481

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_96_157-5_481

Page: cote 157-5, scan 481. Written by tools/done.py from out/progress.log, 2026-12-03 17:07:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:02:22 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=18
2026-12-03 17:03:11 UTC  CROP  P03 P03_c01.jpg scan_box=1394,442,1671,552 size=700x278
2026-12-03 17:03:12 UTC  CROP  P04 P04_c01.jpg scan_box=353,560,462,663 size=700x661
2026-12-03 17:03:13 UTC  CROP  P06 P06_c01.jpg scan_box=1048,640,1277,747 size=700x327
2026-12-03 17:03:14 UTC  CROP  P07 P07_c01.jpg scan_box=579,804,769,898 size=700x346
2026-12-03 17:03:14 UTC  CROP  P11 P11_c01.jpg scan_box=1175,1189,1484,1322 size=700x301
2026-12-03 17:03:15 UTC  CROP  P12 P12_c01.jpg scan_box=322,1449,761,1608 size=700x254
2026-12-03 17:03:16 UTC  CROP  P14 P14_c01.jpg scan_box=580,1575,774,1678 size=700x372
2026-12-03 17:03:17 UTC  CROP  P15 P15_c01.jpg scan_box=253,1851,553,1968 size=700x273
2026-12-03 17:03:18 UTC  CROP  P16 P16_c01.jpg scan_box=1462,1762,1671,1863 size=700x338
2026-12-03 17:03:18 UTC  CROP  P17 P17_c01.jpg scan_box=1459,1901,1676,2012 size=700x358
2026-12-03 17:03:19 UTC  CROP  P18 P18_c01.jpg scan_box=554,2139,694,2289 size=653x700
2026-12-03 17:03:20 UTC  CROP  P18 P18_c02.jpg scan_box=909,2108,1149,2220 size=700x327
2026-12-03 17:04:36 UTC  CROP  P05 P05_c01.jpg scan_box=775,543,956,658 size=700x445
2026-12-03 17:04:52 UTC  READINGS  places=11 letters=11 seen_sha256=e3f2eec9b32650a2c96d5fe6737c740868c949914806317c01ac8972d1f6b094
2026-12-03 17:06:15 UTC  CROP  X01 X01_c01.jpg scan_box=230,676,470,781 size=700x306 on=G02
2026-12-03 17:07:07 UTC  APPLY  places=11 changed=4 page_sha256=c98e98292c06c902181674a68064c62688f72201d84a56e70a5cf9337c9b4149 answers_sha256=5a2bcf7f87979c54a76ddbafb9ab78035d523f906f42a8ce5d7b15df8789c532 unknown_commands=0
2026-12-03 17:07:07 UTC  DONE  all conditions hold
```
