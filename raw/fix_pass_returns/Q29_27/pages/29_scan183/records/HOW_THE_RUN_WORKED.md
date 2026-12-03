# How the run worked: Q29_27_29_183

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_27_29_183

Page: cote 29, scan 183. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:36:10 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=25
2026-12-03 14:37:24 UTC  CROP  P02 P02_c01.jpg scan_box=588,54,859,298 size=700x630
2026-12-03 14:37:24 UTC  CROP  P03 P03_c01.jpg scan_box=222,339,602,443 size=700x192
2026-12-03 14:37:24 UTC  CROP  P03 P03_c02.jpg scan_box=814,453,1283,547 size=700x140
2026-12-03 14:37:25 UTC  CROP  P05 P05_c01.jpg scan_box=238,580,406,660 size=700x333
2026-12-03 14:37:25 UTC  CROP  P10 P10_c01.jpg scan_box=304,995,513,1061 size=700x221
2026-12-03 14:37:25 UTC  CROP  P13 P13_c01.jpg scan_box=993,1056,1126,1141 size=700x447
2026-12-03 14:37:25 UTC  CROP  P14 P14_c01.jpg scan_box=260,1153,747,1265 size=700x161
2026-12-03 14:37:25 UTC  CROP  P15 P15_c01.jpg scan_box=969,1138,1110,1225 size=700x432
2026-12-03 14:37:25 UTC  CROP  P16 P16_c01.jpg scan_box=981,1269,1679,1375 size=700x106
2026-12-03 14:37:26 UTC  CROP  P18 P18_c01.jpg scan_box=1274,1376,1390,1455 size=700x477
2026-12-03 14:37:26 UTC  CROP  P19 P19_c01.jpg scan_box=333,1596,450,1681 size=700x509 on=G05
2026-12-03 14:37:26 UTC  CROP  P19 P19_c02.jpg scan_box=453,1579,932,1674 size=700x139 on=G05
2026-12-03 14:37:26 UTC  CROP  P22 P22_c01.jpg scan_box=1301,1952,1436,2022 size=700x363
2026-12-03 14:37:26 UTC  CROP  P23 P23_c01.jpg scan_box=1474,1948,1645,2022 size=700x303
2026-12-03 14:37:26 UTC  CROP  P25 P25_c01.jpg scan_box=889,1998,1030,2079 size=700x402
2026-12-03 14:37:26 UTC  CROP  P26 P26_c01.jpg scan_box=360,2095,673,2157 size=700x139
2026-12-03 14:37:27 UTC  CROP  P27 P27_c01.jpg scan_box=19,2053,286,2157 size=700x273 on=G05
2026-12-03 14:38:46 UTC  READINGS  places=19 letters=38 seen_sha256=1504b0d9c13102de43591439a0dbd4ff80d9259bae09ddba0c5a31747b3bc772
2026-12-03 14:40:14 UTC  CROP  P10 P10_c02.jpg scan_box=302,988,401,1084 size=700x679
2026-12-03 14:40:14 UTC  CROP  P23 P23_c02.jpg scan_box=1288,1943,1646,2085 size=700x278
2026-12-03 14:40:14 UTC  CROP  P27 P27_c02.jpg scan_box=19,2020,288,2143 size=700x320 on=G05
2026-12-03 14:40:14 UTC  CROP  X01 X01_c01.jpg scan_box=431,1952,972,2034 size=700x106 on=G05
2026-12-03 14:42:19 UTC  CROP  P20 P20_c01.jpg scan_box=889,1682,1280,1795 size=700x202 on=G05
2026-12-03 14:44:28 UTC  APPLY  places=19 changed=5 page_sha256=cc54beff7846e0521ecb9e60a565cacd0ae986e5a34473091e3241e020953810 answers_sha256=890159d2165e641e3a8dfeddd0da04a8d499029101e230a9292040fcdd10f152 unknown_commands=1
2026-12-03 14:44:28 UTC  DONE  all conditions hold
2026-12-03 14:45:11 UTC  DONE  all conditions hold
2026-12-03 14:45:37 UTC  DONE  all conditions hold
```
