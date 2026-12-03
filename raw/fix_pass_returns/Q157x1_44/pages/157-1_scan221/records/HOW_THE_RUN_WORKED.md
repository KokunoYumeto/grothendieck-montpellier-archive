# How the run worked: Q157x1_44_157-1_221

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_44_157-1_221

Page: cote 157-1, scan 221. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:37 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=25
2026-12-03 15:43:15 UTC  CROP  P03 P03_c01.jpg scan_box=601,184,881,270 size=700x215
2026-12-03 15:43:15 UTC  CROP  P04 P04_c01.jpg scan_box=235,302,568,426 size=700x261
2026-12-03 15:43:15 UTC  CROP  P07 P07_c01.jpg scan_box=526,937,644,1030 size=700x552
2026-12-03 15:43:16 UTC  CROP  P09 P09_c01.jpg scan_box=751,1048,1051,1117 size=700x161
2026-12-03 15:43:16 UTC  CROP  P10 P10_c01.jpg scan_box=1486,1017,1615,1078 size=700x331
2026-12-03 15:43:16 UTC  CROP  P16 P16_c01.jpg scan_box=615,1553,791,1625 size=700x286
2026-12-03 15:43:17 UTC  CROP  P21 P21_c01.jpg scan_box=250,1994,301,2077 size=430x700
2026-12-03 15:43:17 UTC  CROP  P23 P23_c01.jpg scan_box=1259,1871,1439,1943 size=700x280
2026-12-03 15:43:17 UTC  CROP  P24 P24_c01.jpg scan_box=267,2080,442,2166 size=700x344
2026-12-03 15:44:08 UTC  CROP  P07 P07_c02.jpg scan_box=1118,924,1261,1018 size=700x460
2026-12-03 15:44:45 UTC  READINGS  places=9 letters=9 seen_sha256=6e5de8365ffb92fafec871a191323159732b5e5c51bb2cd107d99368bbe58ddf
2026-12-03 15:46:24 UTC  CROP  P15 P15_c01.jpg scan_box=775,1448,1064,1559 size=700x269 on=G03
2026-12-03 15:47:28 UTC  APPLY  places=9 changed=6 page_sha256=c109f9ff8ab45272bc00401f536c24a57f0c919dcb613acd3b10f1307391a7f1 answers_sha256=b2ed71af6e86506ad0f3a66e85c4554635313c9829f4c064597177d65e887d18 unknown_commands=0
2026-12-03 15:47:29 UTC  DONE  all conditions hold
```
