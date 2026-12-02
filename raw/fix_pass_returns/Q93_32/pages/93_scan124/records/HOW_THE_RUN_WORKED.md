# How the run worked: Q93_32_93_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_32_93_124

Page: cote 93, scan 124. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |

Changed without a close-up: X01 (none (G01 x0.77)).

## The log

```
2026-12-02 08:37:35 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=26
2026-12-02 08:39:02 UTC  CROP  P02 P02_c01.jpg scan_box=872,148,1021,210 size=700x291
2026-12-02 08:39:03 UTC  CROP  P03 P03_c01.jpg scan_box=556,237,865,311 size=700x168
2026-12-02 08:39:03 UTC  CROP  P06 P06_c01.jpg scan_box=300,377,780,453 size=700x111
2026-12-02 08:39:03 UTC  CROP  P08 P08_c01.jpg scan_box=1105,606,1330,685 size=700x246 on=G02
2026-12-02 08:39:03 UTC  CROP  P09 P09_c01.jpg scan_box=1222,694,1473,769 size=700x209
2026-12-02 08:39:03 UTC  CROP  P10 P10_c01.jpg scan_box=745,781,1024,903 size=700x306 on=G03
2026-12-02 08:39:04 UTC  CROP  P11 P11_c01.jpg scan_box=555,905,869,986 size=700x181 on=G03
2026-12-02 08:39:04 UTC  CROP  P12 P12_c01.jpg scan_box=1083,911,1332,973 size=700x174 on=G03
2026-12-02 08:39:04 UTC  CROP  P13 P13_c01.jpg scan_box=554,986,997,1089 size=700x163 on=G03
2026-12-02 08:39:04 UTC  CROP  P16 P16_c01.jpg scan_box=684,1172,1339,1269 size=700x104 on=G05
2026-12-02 08:39:05 UTC  CROP  P17 P17_c01.jpg scan_box=1030,1305,1385,1367 size=700x122 on=G05
2026-12-02 08:39:05 UTC  CROP  P18 P18_c01.jpg scan_box=338,1378,479,1475 size=700x482 on=G05
2026-12-02 08:39:05 UTC  CROP  P19 P19_c01.jpg scan_box=491,1376,984,1444 size=700x97 on=G05
2026-12-02 08:39:05 UTC  CROP  P20 P20_c01.jpg scan_box=332,1440,596,1503 size=700x167 on=G05
2026-12-02 08:39:05 UTC  CROP  P21 P21_c01.jpg scan_box=668,1495,1357,1574 size=700x80
2026-12-02 08:39:05 UTC  CROP  P21 P21_c02.jpg scan_box=324,1947,923,2124 size=700x207 on=G06
2026-12-02 08:39:06 UTC  CROP  P22 P22_c01.jpg scan_box=1781,48,2123,127 size=700x162 on=G01
2026-12-02 08:39:06 UTC  CROP  P23 P23_c01.jpg scan_box=2466,19,2985,155 size=700x183 on=G01
2026-12-02 08:39:06 UTC  CROP  P24 P24_c01.jpg scan_box=2312,147,2604,198 size=700x122 on=G01
2026-12-02 08:39:06 UTC  CROP  P25 P25_c01.jpg scan_box=2081,238,2404,335 size=700x210 on=G01
2026-12-02 08:39:06 UTC  CROP  P26 P26_c01.jpg scan_box=2068,327,2339,414 size=700x225 on=G01
2026-12-02 08:39:07 UTC  CROP  P27 P27_c01.jpg scan_box=751,827,985,903 size=700x227 on=G03
2026-12-02 08:40:10 UTC  CROP  P16 P16_c02.jpg scan_box=316,1251,980,1329 size=700x82 on=G05
2026-12-02 08:40:10 UTC  CROP  P19 P19_c02.jpg scan_box=499,1378,646,1439 size=700x290 on=G05
2026-12-02 08:40:10 UTC  CROP  P24 P24_c02.jpg scan_box=1815,186,2117,248 size=700x144 on=G01
2026-12-02 08:40:50 UTC  READINGS  places=21 letters=42 seen_sha256=265183472e42a1c26584243bb403ae89fd29d097f3be94b92487fe07353f94b7
2026-12-02 08:43:22 UTC  CROP  P27 P27_c02.jpg scan_box=2458,16,2985,155 size=700x185 on=G01
2026-12-02 08:43:22 UTC  CROP  X02 X02_c01.jpg scan_box=1896,186,2046,252 size=700x308 on=G01
2026-12-02 08:43:22 UTC  CROP  X03 X03_c01.jpg scan_box=914,1303,1130,1370 size=700x217 on=G05
2026-12-02 08:46:55 UTC  APPLY  places=21 changed=14 page_sha256=5c2694d5e8e0619177c285d5e195766f27429690450369f3a5197df47792a2d2 answers_sha256=653f1cdc0daa9619c58feee878834e34c7b679e3d79dee86311fb606e5de176e unknown_commands=0
2026-12-02 08:46:55 UTC  DONE  all conditions hold
2026-12-02 09:16:04 UTC  APPLY  places=21 changed=14 page_sha256=5c2694d5e8e0619177c285d5e195766f27429690450369f3a5197df47792a2d2 answers_sha256=17ab65c9926da01bc0674176bc9f140edb3da1eea8d9d90185b1df8139b6c90a unknown_commands=0
2026-12-02 09:16:04 UTC  DONE  all conditions hold
2026-12-02 09:17:10 UTC  DONE  all conditions hold
```
