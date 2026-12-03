# How the run worked: Q157x5_74_157-5_374

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_74_157-5_374

Page: cote 157-5, scan 374. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:16:50 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=24
2026-12-03 20:17:00 UTC  CROP  P01 P01_c01.jpg scan_box=406,119,599,227 size=700x392
2026-12-03 20:17:00 UTC  CROP  P05 P05_c01.jpg scan_box=656,548,1130,703 size=700x229
2026-12-03 20:17:00 UTC  CROP  P05 P05_c02.jpg scan_box=1067,519,1516,681 size=700x253
2026-12-03 20:17:00 UTC  CROP  P07 P07_c01.jpg scan_box=250,921,731,1087 size=700x242
2026-12-03 20:17:00 UTC  CROP  P08 P08_c01.jpg scan_box=677,867,1149,1000 size=700x197
2026-12-03 20:17:00 UTC  CROP  P08 P08_c02.jpg scan_box=1105,814,1574,958 size=700x215
2026-12-03 20:17:00 UTC  CROP  P10 P10_c01.jpg scan_box=514,1133,787,1269 size=700x349
2026-12-03 20:17:00 UTC  CROP  P23 P23_c01.jpg scan_box=424,2214,714,2321 size=700x258
2026-12-03 20:17:01 UTC  CROP  P24 P24_c01.jpg scan_box=956,2163,1191,2292 size=700x384
2026-12-03 20:17:01 UTC  CROP  P26 P26_c01.jpg scan_box=1257,2091,1663,2350 size=700x447 on=G03
2026-12-03 20:17:16 UTC  READINGS  places=8 letters=8 seen_sha256=e09a068d0b7c8cc02ac0d5f372b86142ff0de68c89855f12d93146455af29f2d
2026-12-03 20:17:24 UTC  CROP  P09 P09_c01.jpg scan_box=709,950,985,1124 size=700x441
2026-12-03 20:17:24 UTC  CROP  P19 P19_c01.jpg scan_box=297,1864,482,1986 size=700x462
2026-12-03 20:17:24 UTC  CROP  P20 P20_c01.jpg scan_box=1243,1725,1558,1869 size=700x320
2026-12-03 20:17:25 UTC  CROP  P22 P22_c01.jpg scan_box=1252,2006,1661,2119 size=700x193
2026-12-03 20:18:20 UTC  APPLY  places=8 changed=4 page_sha256=dd6245c4a053a6ef5755e2f3c64c1e758587d54add2da0200cb3cfee2e251614 answers_sha256=bb817d12c8c57ba2b7411158e0a45ac8d868d2b1d62807124d4a9b750ceb3dfc unknown_commands=0
2026-12-03 20:18:20 UTC  DONE  all conditions hold
2026-12-03 20:18:41 UTC  DONE  all conditions hold
```
