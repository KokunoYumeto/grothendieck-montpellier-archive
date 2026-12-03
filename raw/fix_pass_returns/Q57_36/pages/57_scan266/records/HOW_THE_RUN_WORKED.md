# How the run worked: Q57_36_57_266

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_36_57_266

Page: cote 57, scan 266. Written by tools/done.py from out/progress.log, 2026-12-03 11:59:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:54:12 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=25
2026-12-03 11:55:02 UTC  CROP  P01 P01_c01.jpg scan_box=363,85,431,137 size=700x535
2026-12-03 11:55:03 UTC  CROP  P02 P02_c01.jpg scan_box=517,165,600,260 size=612x700
2026-12-03 11:55:03 UTC  CROP  P05 P05_c01.jpg scan_box=1064,287,1235,373 size=700x352
2026-12-03 11:55:03 UTC  CROP  P08 P08_c01.jpg scan_box=862,728,1310,799 size=700x111
2026-12-03 11:55:04 UTC  CROP  P09 P09_c01.jpg scan_box=299,840,554,915 size=700x206
2026-12-03 11:55:04 UTC  CROP  P11 P11_c01.jpg scan_box=441,944,856,1032 size=700x148
2026-12-03 11:55:05 UTC  CROP  P14 P14_c01.jpg scan_box=313,1135,534,1230 size=700x301
2026-12-03 11:55:05 UTC  CROP  P15 P15_c01.jpg scan_box=555,1140,695,1229 size=700x445
2026-12-03 11:55:06 UTC  CROP  P16 P16_c01.jpg scan_box=1425,1029,1665,1195 size=700x484
2026-12-03 11:55:06 UTC  CROP  P17 P17_c01.jpg scan_box=835,1226,1148,1324 size=700x219
2026-12-03 11:55:06 UTC  CROP  P18 P18_c01.jpg scan_box=1143,1218,1214,1307 size=558x700
2026-12-03 11:55:07 UTC  CROP  P20 P20_c01.jpg scan_box=865,1335,990,1408 size=700x409
2026-12-03 11:55:07 UTC  CROP  P21 P21_c01.jpg scan_box=1295,1379,1429,1492 size=700x590
2026-12-03 11:55:08 UTC  CROP  P23 P23_c01.jpg scan_box=818,1604,971,1696 size=700x421
2026-12-03 11:55:08 UTC  CROP  P24 P24_c01.jpg scan_box=1394,1735,1506,1809 size=700x462
2026-12-03 11:55:09 UTC  CROP  P25 P25_c01.jpg scan_box=543,1898,700,2026 size=700x571
2026-12-03 11:55:09 UTC  CROP  P26 P26_c01.jpg scan_box=1430,1012,1666,1176 size=700x486 on=G02
2026-12-03 11:56:02 UTC  READINGS  places=18 letters=36 seen_sha256=e82a3e062d16621c5250007aad9857a2f795aca370c6407ca26d7b0403d1e8ae
2026-12-03 11:57:12 UTC  CROP  P08 P08_c02.jpg scan_box=455,715,693,815 size=700x294
2026-12-03 11:57:12 UTC  CROP  P16 P16_c02.jpg scan_box=839,1092,1406,1211 size=700x147
2026-12-03 11:57:13 UTC  CROP  P25 P25_c02.jpg scan_box=379,1885,701,2028 size=700x311
2026-12-03 11:58:45 UTC  CROP  X01 X01_c01.jpg scan_box=974,1227,1184,1301 size=700x247 on=G03
2026-12-03 11:59:42 UTC  APPLY  places=18 changed=8 page_sha256=15e275af8858004fc658f28de8b6bd45f132189ff973414eb6b93383ae525ae9 answers_sha256=b80bb433137ee2d3d1b10059c1ec8488db7c23a3d584b3bd75eddf15b7278b1d unknown_commands=0
2026-12-03 11:59:42 UTC  DONE  all conditions hold
```
