# How the run worked: Q157x5_44_157-5_221

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_44_157-5_221

Page: cote 157-5, scan 221. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:08 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=28
2026-12-03 15:21:57 UTC  CROP  P01 P01_c01.jpg scan_box=473,251,561,334 size=700x660
2026-12-03 15:21:57 UTC  CROP  P02 P02_c01.jpg scan_box=599,203,1057,332 size=700x197
2026-12-03 15:21:58 UTC  CROP  P03 P03_c01.jpg scan_box=260,312,721,495 size=700x278
2026-12-03 15:21:58 UTC  CROP  P08 P08_c01.jpg scan_box=907,730,1030,798 size=700x387
2026-12-03 15:21:58 UTC  CROP  P10 P10_c01.jpg scan_box=1164,667,1440,768 size=700x256
2026-12-03 15:21:58 UTC  CROP  P11 P11_c01.jpg scan_box=576,920,742,1006 size=700x363 on=G02
2026-12-03 15:21:59 UTC  CROP  P13 P13_c01.jpg scan_box=292,1064,632,1213 size=700x307
2026-12-03 15:21:59 UTC  CROP  P17 P17_c01.jpg scan_box=1411,1056,1660,1158 size=700x287 on=G02
2026-12-03 15:21:59 UTC  CROP  P21 P21_c01.jpg scan_box=861,1961,1133,2064 size=700x265
2026-12-03 15:21:59 UTC  CROP  P24 P24_c01.jpg scan_box=1162,2021,1537,2117 size=700x179
2026-12-03 15:22:00 UTC  CROP  P25 P25_c01.jpg scan_box=337,2161,572,2274 size=700x337
2026-12-03 15:22:00 UTC  CROP  P27 P27_c01.jpg scan_box=740,2118,1026,2251 size=700x326
2026-12-03 15:22:00 UTC  CROP  P28 P28_c01.jpg scan_box=1417,2232,1627,2322 size=700x300
2026-12-03 15:22:01 UTC  CROP  X01 X01_c01.jpg scan_box=982,1307,1248,1399 size=700x242 on=G03
2026-12-03 15:22:59 UTC  CROP  P17 P17_c02.jpg scan_box=1516,1048,1680,1157 size=700x465 on=page.jpg
2026-12-03 15:23:29 UTC  READINGS  places=13 letters=13 seen_sha256=5e5ed98fc13d5dd7692572b04f289d969be42f9210387cb2c52daeee2146492a
2026-12-03 15:26:03 UTC  APPLY  places=13 changed=10 page_sha256=d86976cdac992840da588dd3051bce6af0f7e40d77dac667de2b6079d46a0683 answers_sha256=0cbb65c834b761b49066643f4c28cbdb2a81b5da30cb20f5cf4e646e35e10d6f unknown_commands=0
2026-12-03 15:26:04 UTC  DONE  all conditions hold
```
