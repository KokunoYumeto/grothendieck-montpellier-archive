# How the run worked: MT34A_34_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run MT34A_34_115

Page: cote 34, scan 115. Written by tools/done.py from out/progress.log, 2026-12-01 14:48:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 14:18:44 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=3
2026-12-01 14:18:59 UTC  CROP  P01 P01_c01.jpg scan_box=538,89,866,176 size=700x186
2026-12-01 14:19:00 UTC  CROP  P01 P01_c02.jpg scan_box=1021,78,1320,178 size=700x234
2026-12-01 14:19:00 UTC  CROP  P01 P01_c03.jpg scan_box=543,194,934,364 size=700x304
2026-12-01 14:19:01 UTC  CROP  P04 P04_c01.jpg scan_box=1405,759,1507,820 size=700x419
2026-12-01 14:19:02 UTC  CROP  P05 P05_c01.jpg scan_box=651,969,964,1069 size=700x224
2026-12-01 14:19:02 UTC  CROP  P05 P05_c02.jpg scan_box=1272,957,1556,1055 size=700x242
2026-12-01 14:19:03 UTC  CROP  P05 P05_c03.jpg scan_box=1106,1232,1250,1300 size=700x331
2026-12-01 14:19:51 UTC  READINGS  places=3 letters=6 seen_sha256=affecfa835cd94cf4221f76aecc493999216fcf35d2502582c206fc1f50b840a
2026-12-01 14:20:04 UTC  CROP  P01 P01_c04.jpg scan_box=1039,84,1134,148 size=700x472
2026-12-01 14:20:21 UTC  CROP  P01 P01_c05.jpg scan_box=706,183,843,247 size=700x327
2026-12-01 14:21:50 UTC  APPLY  places=3 changed=2 page_sha256=d14150c46f281ae2b597bb1a5d204f94c6cb6a51faca2284affb3f23b567dcdb answers_sha256=d0d02b87f75f076d96a0ac2e3f5e96ff96756431f3029b15dd22a2d6f9571d7e unknown_commands=0
2026-12-01 14:21:51 UTC  DONE  all conditions hold
2026-12-01 14:47:51 UTC  APPLY  places=3 changed=2 page_sha256=d14150c46f281ae2b597bb1a5d204f94c6cb6a51faca2284affb3f23b567dcdb answers_sha256=08217c05f4ef0ae75052b7138d4081ebd34d2bf100088f56ae5965a0e8b74eae unknown_commands=0
2026-12-01 14:47:52 UTC  DONE  all conditions hold
2026-12-01 14:48:07 UTC  DONE  all conditions hold
```
