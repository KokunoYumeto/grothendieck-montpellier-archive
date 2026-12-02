# How the run worked: Q156x5s_03_156-5_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_03_156-5_023

Page: cote 156-5, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 11 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:00:06 UTC  PLACES  places=19 pictures=2 his=0 placed_by_map=27
2026-12-02 16:02:17 UTC  CROP  P01 P01_c01.jpg scan_box=238,96,461,191 size=700x298
2026-12-02 16:02:17 UTC  CROP  P03 P03_c01.jpg scan_box=798,154,1542,318 size=700x154
2026-12-02 16:02:17 UTC  CROP  P06 P06_c01.jpg scan_box=636,443,842,545 size=700x347
2026-12-02 16:02:17 UTC  CROP  P10 P10_c01.jpg scan_box=1018,723,1654,883 size=700x176
2026-12-02 16:02:17 UTC  CROP  P11 P11_c01.jpg scan_box=430,885,755,998 size=700x243
2026-12-02 16:02:17 UTC  CROP  P12 P12_c01.jpg scan_box=727,874,1191,985 size=700x167
2026-12-02 16:02:18 UTC  CROP  P13 P13_c01.jpg scan_box=245,990,403,1083 size=700x412
2026-12-02 16:02:18 UTC  CROP  P15 P15_c01.jpg scan_box=1158,990,1611,1091 size=700x156
2026-12-02 16:02:18 UTC  CROP  P16 P16_c01.jpg scan_box=285,1125,618,1230 size=700x221
2026-12-02 16:02:18 UTC  CROP  P17 P17_c01.jpg scan_box=851,1073,1167,1180 size=700x237
2026-12-02 16:02:18 UTC  CROP  P18 P18_c01.jpg scan_box=1334,1056,1622,1182 size=700x306
2026-12-02 16:02:18 UTC  CROP  P19 P19_c01.jpg scan_box=399,1190,646,1304 size=700x323
2026-12-02 16:02:18 UTC  CROP  P21 P21_c01.jpg scan_box=660,1678,1466,1795 size=700x102
2026-12-02 16:02:19 UTC  CROP  P22 P22_c01.jpg scan_box=473,1864,672,1998 size=700x471
2026-12-02 16:02:19 UTC  CROP  P23 P23_c01.jpg scan_box=1310,1974,1615,2083 size=700x250
2026-12-02 16:02:19 UTC  CROP  P24 P24_c01.jpg scan_box=795,2047,1302,2168 size=700x167
2026-12-02 16:02:19 UTC  CROP  P25 P25_c01.jpg scan_box=297,2143,919,2235 size=700x104
2026-12-02 16:02:19 UTC  CROP  P27 P27_c01.jpg scan_box=1053,2218,1456,2334 size=700x201
2026-12-02 16:02:19 UTC  CROP  P28 P28_c01.jpg scan_box=26,1385,442,1832 size=651x700 on=G02
2026-12-02 16:03:28 UTC  CROP  P19 P19_c02.jpg scan_box=436,1204,638,1286 size=700x284
2026-12-02 16:03:28 UTC  CROP  P25 P25_c02.jpg scan_box=295,2188,919,2271 size=700x93
2026-12-02 16:04:33 UTC  READINGS  places=19 letters=27 seen_sha256=07b0ffc1c1f3a5c4469d561d4e9ad7b9fa3622d7e06c445bdd437027f92266a7
2026-12-02 16:24:23 UTC  APPLY  places=19 changed=9 page_sha256=d6701ca5a08875d2113582b66492a800e0f5f67e1bbdcdcb8bb6fdf22791ea7a answers_sha256=984ab539e176b0f5144caafe28953d86447391e3e2e529953d32b253d77acb7c unknown_commands=0
2026-12-02 16:24:24 UTC  DONE  all conditions hold
2026-12-02 16:27:26 UTC  DONE  all conditions hold
```
