# How the run worked: Q157x5_21_157-5_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_21_157-5_107

Page: cote 157-5, scan 107. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:11:32 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=17
2026-12-03 20:11:39 UTC  CROP  P03 P03_c01.jpg scan_box=1259,270,1525,354 size=700x221
2026-12-03 20:11:39 UTC  CROP  P11 P11_c01.jpg scan_box=827,1316,1164,1440 size=700x258
2026-12-03 20:11:39 UTC  CROP  P14 P14_c01.jpg scan_box=216,1357,699,1690 size=700x483
2026-12-03 20:11:39 UTC  CROP  P15 P15_c01.jpg scan_box=836,1391,1589,1615 size=700x208
2026-12-03 20:11:39 UTC  CROP  P17 P17_c01.jpg scan_box=787,1749,1624,1888 size=700x116
2026-12-03 20:11:39 UTC  CROP  P17 P17_c02.jpg scan_box=521,1850,1298,2026 size=700x159
2026-12-03 20:11:39 UTC  CROP  P17 P17_c03.jpg scan_box=261,2009,1105,2346 size=700x280
2026-12-03 20:11:40 UTC  CROP  P17 P17_c04.jpg scan_box=912,1978,1624,2340 size=700x356
2026-12-03 20:11:53 UTC  READINGS  places=5 letters=5 seen_sha256=bfb697ceb85e10f70f33200ec0898904b3bc0434a17a82c0f0c0f2de3db00822
2026-12-03 20:12:00 UTC  CROP  P07 P07_c01.jpg scan_box=1186,950,1649,1122 size=700x260
2026-12-03 20:12:28 UTC  APPLY  places=5 changed=5 page_sha256=9e529451fde01f844a2c22d38de6cc3c8f5ea2e3420cc7f9d14aa6d38af0e80d answers_sha256=da48df29ff64e480651f417f88ce71d90b10df97101e806e992adf43c45b7a96 unknown_commands=0
2026-12-03 20:12:28 UTC  DONE  all conditions hold
2026-12-03 20:14:52 UTC  DONE  all conditions hold
```
