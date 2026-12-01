# How the run worked: P84_08_84_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_08_84_040

Page: cote 84, scan 40. Written by tools/done.py from out/progress.log, 2026-12-01 18:41:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:37:40 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=16
2026-12-01 18:38:32 UTC  CROP  P02 P02_c01.jpg scan_box=444,346,769,411 size=700x140
2026-12-01 18:38:33 UTC  CROP  P02 P02_c02.jpg scan_box=460,151,715,243 size=700x253
2026-12-01 18:38:34 UTC  CROP  P02 P02_c03.jpg scan_box=487,246,762,351 size=700x267
2026-12-01 18:38:35 UTC  CROP  P03 P03_c01.jpg scan_box=646,425,931,528 size=700x253
2026-12-01 18:38:35 UTC  CROP  P10 P10_c01.jpg scan_box=717,1152,961,1256 size=700x298
2026-12-01 18:38:36 UTC  CROP  P14 P14_c01.jpg scan_box=512,1566,1064,1704 size=700x175
2026-12-01 18:38:37 UTC  CROP  P14 P14_c02.jpg scan_box=534,1716,930,1907 size=700x338
2026-12-01 18:38:38 UTC  CROP  P15 P15_c01.jpg scan_box=233,1940,560,2077 size=700x293 on=G05
2026-12-01 18:38:39 UTC  CROP  P16 P16_c01.jpg scan_box=552,1956,1098,2102 size=700x187
2026-12-01 18:38:39 UTC  CROP  P16 P16_c02.jpg scan_box=557,2111,997,2229 size=700x188
2026-12-01 18:38:40 UTC  CROP  P16 P16_c03.jpg scan_box=871,2189,1470,2297 size=700x126
2026-12-01 18:39:36 UTC  READINGS  places=8 letters=16 seen_sha256=12e6fba6237c29ad8af12801a6ee283205562d5fff7734abcdae8b8939e89ab4
2026-12-01 18:39:55 UTC  CROP  P02 P02_c04.jpg scan_box=1296,144,1517,202 size=700x184
2026-12-01 18:41:08 UTC  APPLY  places=8 changed=2 page_sha256=9c0c38cd3bacf15f2b85cf3a70bf30cdcd6f5a74cf5ff20a2ede0fd3c1e5716e answers_sha256=58748433739c864667cecb38caeead5c257c6be9621a865f0f583f65170c3fb0 unknown_commands=0
2026-12-01 18:41:08 UTC  DONE  all conditions hold
```
