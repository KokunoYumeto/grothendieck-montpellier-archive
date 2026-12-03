# How the run worked: Q157x5_30_157-5_152

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_30_157-5_152

Page: cote 157-5, scan 152. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:50 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=15
2026-12-03 15:41:32 UTC  CROP  P01 P01_c01.jpg scan_box=762,105,1109,230 size=700x252
2026-12-03 15:41:32 UTC  CROP  P05 P05_c01.jpg scan_box=638,614,940,741 size=700x294
2026-12-03 15:41:33 UTC  CROP  P06 P06_c01.jpg scan_box=1076,588,1674,711 size=700x144
2026-12-03 15:41:33 UTC  CROP  P07 P07_c01.jpg scan_box=1003,671,1255,763 size=700x256
2026-12-03 15:41:33 UTC  CROP  P08 P08_c01.jpg scan_box=635,796,1219,886 size=700x108
2026-12-03 15:41:33 UTC  CROP  P09 P09_c01.jpg scan_box=600,847,1246,935 size=700x95
2026-12-03 15:41:34 UTC  CROP  P10 P10_c01.jpg scan_box=1307,864,1595,998 size=700x326
2026-12-03 15:41:34 UTC  CROP  P11 P11_c01.jpg scan_box=629,1259,711,1358 size=580x700
2026-12-03 15:41:34 UTC  CROP  P12 P12_c01.jpg scan_box=628,1480,727,1570 size=700x636
2026-12-03 15:41:34 UTC  CROP  P13 P13_c01.jpg scan_box=1076,1444,1392,1564 size=700x266
2026-12-03 15:41:35 UTC  CROP  P14 P14_c01.jpg scan_box=945,1788,1468,1929 size=700x189
2026-12-03 15:41:35 UTC  CROP  P15 P15_c01.jpg scan_box=831,2077,1197,2197 size=700x230
2026-12-03 15:41:35 UTC  CROP  P16 P16_c01.jpg scan_box=331,3,716,439 size=618x700 on=page.jpg
2026-12-03 15:41:35 UTC  CROP  P16 P16_c02.jpg scan_box=11,455,396,982 size=511x700 on=page.jpg
2026-12-03 15:43:33 UTC  CROP  P16 P16_c03.jpg scan_box=103,155,536,659 size=601x700 on=page.jpg
2026-12-03 15:44:18 UTC  READINGS  places=13 letters=13 seen_sha256=0045e7c879e4d335ec30eff227952149112997ceb3fbc63e1eea4618875a5278
2026-12-03 15:46:40 UTC  CROP  P16 P16_c04.jpg scan_box=201,250,381,443 size=653x700
2026-12-03 15:48:43 UTC  APPLY  places=13 changed=10 page_sha256=e8cd889a8e8a399bd6847eebb0f1e2df580d6253e58770ed3198d40cfd651df5 answers_sha256=fae6bdda4c069cc633a66e19180d5f5258423f04ce82fc3e006370a57529367a unknown_commands=0
2026-12-03 15:48:43 UTC  DONE  all conditions hold
2026-12-03 16:03:21 UTC  DONE  all conditions hold
```
