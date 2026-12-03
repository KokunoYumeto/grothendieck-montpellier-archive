# How the run worked: Q157x5_07_157-5_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_07_157-5_038

Page: cote 157-5, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:03 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=14
2026-12-03 15:49:08 UTC  CROP  P01 P01_c01.jpg scan_box=704,148,1185,247 size=700x144
2026-12-03 15:49:09 UTC  CROP  P02 P02_c01.jpg scan_box=238,452,404,550 size=700x413
2026-12-03 15:49:09 UTC  CROP  P04 P04_c01.jpg scan_box=1404,516,1667,604 size=700x234
2026-12-03 15:49:10 UTC  CROP  P06 P06_c01.jpg scan_box=614,891,978,991 size=700x192
2026-12-03 15:49:10 UTC  CROP  P06 P06_c02.jpg scan_box=992,877,1319,985 size=700x231
2026-12-03 15:49:11 UTC  CROP  P09 P09_c01.jpg scan_box=1179,1237,1297,1311 size=700x439
2026-12-03 15:49:12 UTC  CROP  P11 P11_c01.jpg scan_box=955,1412,1254,1521 size=700x255
2026-12-03 15:49:12 UTC  CROP  P11 P11_c02.jpg scan_box=1048,1505,1450,1643 size=700x240
2026-12-03 15:49:13 UTC  CROP  P13 P13_c01.jpg scan_box=609,1989,1031,2138 size=700x247
2026-12-03 15:49:13 UTC  CROP  P14 P14_c01.jpg scan_box=1047,2096,1270,2230 size=700x421
2026-12-03 15:50:21 UTC  READINGS  places=8 letters=8 seen_sha256=b3c957285a29c41be27179c57e5f82104540941fffbb1e6ebdba10a2471f31bf
2026-12-03 15:52:21 UTC  CROP  X01 X01_c01.jpg scan_box=650,1223,974,1330 size=700x231 on=G03
2026-12-03 15:58:17 UTC  APPLY  places=8 changed=8 page_sha256=c88066e5744d54ad79cae7ab31fa0df998805de957b51105b8bc0c0c1ae8db9a answers_sha256=71a57938023fc4d45e2becc2d8a82483bbcd6f59bb26d8fe9220f96ef1ec7f0c unknown_commands=0
2026-12-03 15:58:18 UTC  DONE  all conditions hold
2026-12-03 15:58:54 UTC  DONE  all conditions hold
```
