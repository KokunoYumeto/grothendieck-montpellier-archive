# How the run worked: Q157x5_30_157-5_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_30_157-5_150

Page: cote 157-5, scan 150. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:50 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=12
2026-12-03 15:28:51 UTC  CROP  P01 P01_c01.jpg scan_box=804,124,949,247 size=700x594
2026-12-03 15:28:51 UTC  CROP  P03 P03_c01.jpg scan_box=233,465,501,555 size=700x235 on=G02
2026-12-03 15:28:51 UTC  CROP  P04 P04_c01.jpg scan_box=1520,462,1681,534 size=700x313
2026-12-03 15:28:52 UTC  CROP  P07 P07_c01.jpg scan_box=1143,1254,1233,1345 size=692x700
2026-12-03 15:28:52 UTC  CROP  P08 P08_c01.jpg scan_box=1365,1174,1493,1291 size=700x640
2026-12-03 15:28:52 UTC  CROP  P10 P10_c01.jpg scan_box=570,2008,646,2078 size=700x645
2026-12-03 15:28:53 UTC  CROP  P10 P10_c02.jpg scan_box=890,1849,1237,1984 size=700x272
2026-12-03 15:28:53 UTC  CROP  P11 P11_c01.jpg scan_box=591,2215,810,2317 size=700x326
2026-12-03 15:29:55 UTC  READINGS  places=7 letters=7 seen_sha256=dc7612d1c7d716bb1a44c976b1c962b74e9fc681aa063b2400c64982e8a52e5f
2026-12-03 15:32:34 UTC  APPLY  places=7 changed=5 page_sha256=8a23aa00c54ec423f902793574bc0d0df06bccedf05b9b4b4253b9c88faef3a1 answers_sha256=59df53b8a108fb341ac881daf7a2a1e8a01fd004917e74d9ac872f454eba96a1 unknown_commands=0
2026-12-03 15:32:34 UTC  DONE  all conditions hold
```
