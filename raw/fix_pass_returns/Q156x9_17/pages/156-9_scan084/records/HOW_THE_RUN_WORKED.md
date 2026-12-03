# How the run worked: Q156x9_17_156-9_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_17_156-9_084

Page: cote 156-9, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 14:48:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:25:20 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=29
2026-12-03 14:26:40 UTC  CROP  P01 P01_c01.jpg scan_box=1252,177,1348,243 size=700x481
2026-12-03 14:26:40 UTC  CROP  P02 P02_c01.jpg scan_box=931,241,1345,337 size=700x162
2026-12-03 14:26:40 UTC  CROP  P03 P03_c01.jpg scan_box=381,381,497,449 size=700x410
2026-12-03 14:26:41 UTC  CROP  P05 P05_c01.jpg scan_box=875,441,1266,519 size=700x140
2026-12-03 14:26:41 UTC  CROP  P06 P06_c01.jpg scan_box=531,531,1089,691 size=700x201
2026-12-03 14:26:41 UTC  CROP  P06 P06_c02.jpg scan_box=1091,508,1663,661 size=700x187
2026-12-03 14:26:41 UTC  CROP  P07 P07_c01.jpg scan_box=737,701,1011,894 size=700x493
2026-12-03 14:26:41 UTC  CROP  P08 P08_c01.jpg scan_box=736,983,1084,1086 size=700x207
2026-12-03 14:26:41 UTC  CROP  P09 P09_c01.jpg scan_box=1240,971,1646,1075 size=700x179
2026-12-03 14:26:42 UTC  CROP  P12 P12_c01.jpg scan_box=568,1303,787,1420 size=700x374
2026-12-03 14:26:42 UTC  CROP  P17 P17_c01.jpg scan_box=397,1580,551,1683 size=700x468
2026-12-03 14:26:42 UTC  CROP  P18 P18_c01.jpg scan_box=533,1659,889,1761 size=700x201
2026-12-03 14:26:42 UTC  CROP  P18 P18_c02.jpg scan_box=917,1643,1315,1749 size=700x186
2026-12-03 14:26:42 UTC  CROP  P19 P19_c01.jpg scan_box=554,1741,1010,1823 size=700x126
2026-12-03 14:26:42 UTC  CROP  P20 P20_c01.jpg scan_box=1009,1802,1218,1876 size=700x248
2026-12-03 14:26:43 UTC  CROP  P22 P22_c01.jpg scan_box=275,1932,783,2013 size=700x112
2026-12-03 14:26:43 UTC  CROP  P23 P23_c01.jpg scan_box=488,2042,969,2144 size=700x148
2026-12-03 14:26:43 UTC  CROP  P23 P23_c02.jpg scan_box=628,2127,1076,2216 size=700x139
2026-12-03 14:26:43 UTC  CROP  P24 P24_c01.jpg scan_box=404,2193,661,2261 size=700x185
2026-12-03 14:26:43 UTC  CROP  P25 P25_c01.jpg scan_box=661,2182,1181,2251 size=700x93
2026-12-03 14:26:43 UTC  CROP  P26 P26_c01.jpg scan_box=433,2242,522,2322 size=700x629
2026-12-03 14:26:44 UTC  CROP  P27 P27_c01.jpg scan_box=1484,2170,1660,2284 size=700x453
2026-12-03 14:26:44 UTC  CROP  P30 P30_c01.jpg scan_box=16,2129,325,2335 size=700x467 on=G06
2026-12-03 14:27:52 UTC  CROP  P08 P08_c02.jpg scan_box=419,984,574,1099 size=700x519
2026-12-03 14:27:52 UTC  CROP  P19 P19_c02.jpg scan_box=226,1819,512,1936 size=700x286
2026-12-03 14:29:00 UTC  READINGS  places=20 letters=37 seen_sha256=754f2efb28c9371f3196e49cff70e6ee840e15edd453992f87d8d2ebcfee104b
2026-12-03 14:33:09 UTC  APPLY  places=20 changed=15 page_sha256=c3baf8a57adf80f84db510742d0ea92b1388ed07bb74eb2327c5c4a798e4f2d5 answers_sha256=23f038c025900f9d730439a1d7d628e36558054dd5d3acb01913c76484dafca6 unknown_commands=0
2026-12-03 14:33:09 UTC  DONE  all conditions hold
2026-12-03 14:48:00 UTC  APPLY  places=20 changed=15 page_sha256=c3baf8a57adf80f84db510742d0ea92b1388ed07bb74eb2327c5c4a798e4f2d5 answers_sha256=87d44055c81035565cc505acb223354a6f90c44764d405734d23d106347724c7 unknown_commands=0
2026-12-03 14:48:00 UTC  DONE  all conditions hold
```
