# How the run worked: Q157x2_44_157-2_218

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_44_157-2_218

Page: cote 157-2, scan 218. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:21 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=20
2026-12-03 15:30:28 UTC  CROP  P02 P02_c01.jpg scan_box=1216,222,1532,328 size=700x235
2026-12-03 15:30:28 UTC  CROP  P03 P03_c01.jpg scan_box=1328,320,1596,406 size=700x225
2026-12-03 15:30:29 UTC  CROP  P05 P05_c01.jpg scan_box=505,722,912,840 size=700x203
2026-12-03 15:30:29 UTC  CROP  P05 P05_c02.jpg scan_box=1026,716,1337,811 size=700x214
2026-12-03 15:30:29 UTC  CROP  P10 P10_c01.jpg scan_box=1098,1189,1181,1274 size=684x700
2026-12-03 15:30:29 UTC  CROP  P11 P11_c01.jpg scan_box=1352,1177,1472,1243 size=700x385
2026-12-03 15:30:30 UTC  CROP  P13 P13_c01.jpg scan_box=517,1692,742,1794 size=700x317
2026-12-03 15:30:30 UTC  CROP  P15 P15_c01.jpg scan_box=265,1847,607,1938 size=700x186
2026-12-03 15:30:30 UTC  CROP  P18 P18_c01.jpg scan_box=236,2076,675,2187 size=700x177
2026-12-03 15:30:30 UTC  CROP  P19 P19_c01.jpg scan_box=273,2205,657,2298 size=700x170
2026-12-03 15:30:31 UTC  CROP  P21 P21_c01.jpg scan_box=11,454,483,1048 size=556x700 on=page.jpg
2026-12-03 15:30:31 UTC  CROP  P22 P22_c01.jpg scan_box=11,1968,435,2343 size=700x619 on=page.jpg
2026-12-03 15:30:31 UTC  CROP  P22 P22_c02.jpg scan_box=303,2036,818,2323 size=700x390 on=page.jpg
2026-12-03 15:32:17 UTC  READINGS  places=11 letters=11 seen_sha256=6ff62d1cba6f66712b6e15a8af4db5e17871591afe08e802e438fb7ce30a493c
2026-12-03 15:33:35 UTC  CROP  P18 P18_c02.jpg scan_box=236,2044,858,2195 size=700x170
2026-12-03 15:33:35 UTC  CROP  P21 P21_c02.jpg scan_box=223,418,579,964 size=456x700 on=page.jpg
2026-12-03 15:35:13 UTC  CROP  X01 X01_c01.jpg scan_box=997,1882,1518,2019 size=700x184 on=G04
2026-12-03 15:36:20 UTC  APPLY  places=11 changed=9 page_sha256=c31568a06f5f53da8f9ac7ac3717c8cb362a241063515acf4c443dc5303d3241 answers_sha256=31fe34ab3089479e70a57af88a7a256303c2250142203f271c33ad5814aa8c36 unknown_commands=0
2026-12-03 15:36:20 UTC  DONE  all conditions hold
2026-12-03 15:58:55 UTC  DONE  all conditions hold
```
