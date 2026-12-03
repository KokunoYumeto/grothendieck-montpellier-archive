# How the run worked: Q157x5_48_157-5_241

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_48_157-5_241

Page: cote 157-5, scan 241. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 1 |

## Places

23 places listed.

| by choice | places |
|---|---|
| mine | 16 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:02 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=26
2026-12-03 15:31:08 UTC  CROP  P01 P01_c01.jpg scan_box=675,157,1047,264 size=700x201
2026-12-03 15:31:09 UTC  CROP  P02 P02_c01.jpg scan_box=488,232,1153,318 size=700x91
2026-12-03 15:31:09 UTC  CROP  P03 P03_c01.jpg scan_box=389,287,670,384 size=700x242
2026-12-03 15:31:09 UTC  CROP  P04 P04_c01.jpg scan_box=275,366,789,475 size=700x148
2026-12-03 15:31:09 UTC  CROP  P05 P05_c01.jpg scan_box=1106,357,1349,439 size=700x236
2026-12-03 15:31:09 UTC  CROP  P06 P06_c01.jpg scan_box=205,546,540,636 size=700x188 on=G01
2026-12-03 15:31:10 UTC  CROP  P08 P08_c01.jpg scan_box=259,686,541,796 size=700x273
2026-12-03 15:31:10 UTC  CROP  P09 P09_c01.jpg scan_box=247,755,464,865 size=700x355
2026-12-03 15:31:10 UTC  CROP  P10 P10_c01.jpg scan_box=1117,686,1509,839 size=700x273
2026-12-03 15:31:10 UTC  CROP  P11 P11_c01.jpg scan_box=238,828,1200,960 size=700x96
2026-12-03 15:31:10 UTC  CROP  P12 P12_c01.jpg scan_box=969,844,1139,962 size=700x486
2026-12-03 15:31:10 UTC  CROP  P13 P13_c01.jpg scan_box=1332,1021,1663,1163 size=700x300
2026-12-03 15:31:11 UTC  CROP  P14 P14_c01.jpg scan_box=395,1309,586,1413 size=700x381
2026-12-03 15:31:11 UTC  CROP  P15 P15_c01.jpg scan_box=1405,1293,1667,1398 size=700x281
2026-12-03 15:31:11 UTC  CROP  P16 P16_c01.jpg scan_box=279,1483,626,1591 size=700x218
2026-12-03 15:31:11 UTC  CROP  P17 P17_c01.jpg scan_box=956,1420,1099,1508 size=700x431
2026-12-03 15:31:11 UTC  CROP  P20 P20_c01.jpg scan_box=200,1672,638,1816 size=700x230
2026-12-03 15:31:12 UTC  CROP  P21 P21_c01.jpg scan_box=583,1607,748,1721 size=700x484
2026-12-03 15:31:12 UTC  CROP  P22 P22_c01.jpg scan_box=784,1568,1022,1688 size=700x353
2026-12-03 15:31:12 UTC  CROP  P23 P23_c01.jpg scan_box=210,1631,693,1786 size=700x225
2026-12-03 15:31:12 UTC  CROP  P24 P24_c01.jpg scan_box=778,1848,1014,1972 size=700x368
2026-12-03 15:31:12 UTC  CROP  P26 P26_c01.jpg scan_box=1477,1982,1594,2088 size=700x634
2026-12-03 15:31:13 UTC  CROP  P27 P27_c01.jpg scan_box=7,566,411,1137 size=495x700 on=page.jpg
2026-12-03 15:32:30 UTC  CROP  P09 P09_c02.jpg scan_box=334,751,539,859 size=700x369
2026-12-03 15:32:30 UTC  CROP  P11 P11_c02.jpg scan_box=1096,727,1352,853 size=700x345
2026-12-03 15:32:30 UTC  CROP  P20 P20_c02.jpg scan_box=1368,1461,1671,1589 size=700x296
2026-12-03 15:32:30 UTC  CROP  P23 P23_c02.jpg scan_box=705,1591,1367,1721 size=700x137
2026-12-03 15:34:25 UTC  READINGS  places=23 letters=23 seen_sha256=5a21a7bb5e88fa90a533b99fc665016dd76f432d9b66d1720f887fa78ba27238
2026-12-03 15:38:49 UTC  CROP  X01 X01_c01.jpg scan_box=609,1552,753,1635 size=700x403 on=G03
2026-12-03 15:41:15 UTC  APPLY  places=23 changed=19 page_sha256=44fe0c8d822f793af82dc3129982a7404637b17ad0943a48f3483df6e6b5ab40 answers_sha256=a011c14e53cd372b265bef4c977f726db656130fcccfa459e7286fb442559182 unknown_commands=0
2026-12-03 15:41:15 UTC  DONE  all conditions hold
2026-12-03 15:43:22 UTC  APPLY  places=23 changed=19 page_sha256=aad7b819e0a280c00711c5ca556c28a9240a49c3c22f4508f7efecd5e0526a35 answers_sha256=46abbf32688a2634d0dd2b3ad96ca3f32cf39beb99f465906b70ead17e5fee73 unknown_commands=0
2026-12-03 15:43:22 UTC  DONE  all conditions hold
2026-12-03 16:03:33 UTC  CROP-REFUSED  X01 used=28 cap=27
2026-12-03 16:03:33 UTC  CROP  X02 X02_c01.jpg scan_box=350,1264,620,1368 size=700x270 on=G02
2026-12-03 16:04:35 UTC  APPLY  places=23 changed=20 page_sha256=6111032d9d8ddeb6565645c200a9147881fced3ae90d5c9fd7a09475bddbd37d answers_sha256=3264a43924038f43ff78810482442468f0850b294ad583f163cfb904a7040630 unknown_commands=0
2026-12-03 16:04:35 UTC  DONE  all conditions hold
2026-12-03 16:06:58 UTC  DONE  all conditions hold
```
