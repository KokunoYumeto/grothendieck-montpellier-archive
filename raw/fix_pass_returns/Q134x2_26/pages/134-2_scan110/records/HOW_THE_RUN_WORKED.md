# How the run worked: Q134x2_26_134-2_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_26_134-2_110

Page: cote 134-2, scan 110. Written by tools/done.py from out/progress.log, 2026-12-02 14:18:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:12:11 UTC  PLACES  places=8 pictures=7 his=0 placed_by_map=27
2026-12-02 13:13:17 UTC  CROP  P02 P02_c01.jpg scan_box=508,195,744,251 size=700x166
2026-12-02 13:13:17 UTC  CROP  P10 P10_c01.jpg scan_box=342,943,540,1001 size=700x205
2026-12-02 13:13:18 UTC  CROP  P13 P13_c01.jpg scan_box=204,1096,438,1151 size=700x165
2026-12-02 13:13:18 UTC  CROP  P19 P19_c01.jpg scan_box=1120,1487,1208,1531 size=700x350
2026-12-02 13:13:19 UTC  CROP  P22 P22_c01.jpg scan_box=1537,1593,1634,1662 size=700x498
2026-12-02 13:13:19 UTC  CROP  P23 P23_c01.jpg scan_box=816,1751,875,1799 size=700x569
2026-12-02 13:13:20 UTC  CROP  P26 P26_c01.jpg scan_box=917,1847,1012,1894 size=700x346
2026-12-02 13:13:20 UTC  CROP  P27 P27_c01.jpg scan_box=939,2298,1003,2350 size=700x569
2026-12-02 13:14:45 UTC  READINGS  places=8 letters=8 seen_sha256=752b1719d4d3039d34b6bb5bb811c2da8fc90667386b139152680fcd3c7292e0
2026-12-02 13:15:55 UTC  CROP  X01 X01_c01.jpg scan_box=1201,198,1409,250 size=700x175 on=G01
2026-12-02 13:15:56 UTC  CROP  X02 X02_c01.jpg scan_box=424,196,521,253 size=700x411 on=G01
2026-12-02 13:17:40 UTC  APPLY  places=8 changed=8 page_sha256=e543de1e1ef9bfa2a2bfd3f97f1f991e4570d92794098df6801150d9d46f8603 answers_sha256=c74eb0862400f6235320c21a242d6be060e61f7cc2bc05015e5aeffe7140de8f unknown_commands=0
2026-12-02 13:17:40 UTC  DONE  all conditions hold
2026-12-02 14:18:53 UTC  DONE  all conditions hold
```
