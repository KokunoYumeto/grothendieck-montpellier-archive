# How the run worked: Q157x5a_01_157-5_534

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_01_157-5_534

Page: cote 157-5, scan 534. Written by tools/done.py from out/progress.log, 2026-12-03 18:08:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:50:24 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=23
2026-12-03 17:51:27 UTC  CROP  P04 P04_c01.jpg scan_box=282,512,381,579 size=700x474
2026-12-03 17:51:27 UTC  CROP  P09 P09_c01.jpg scan_box=510,1037,932,1181 size=700x239 on=G02
2026-12-03 17:51:28 UTC  CROP  P10 P10_c01.jpg scan_box=1079,1173,1193,1286 size=700x694
2026-12-03 17:51:28 UTC  CROP  P12 P12_c01.jpg scan_box=425,1310,1011,1460 size=700x179 on=G04
2026-12-03 17:51:28 UTC  CROP  P12 P12_c02.jpg scan_box=936,1262,1376,1430 size=700x267 on=G04
2026-12-03 17:51:29 UTC  CROP  P13 P13_c01.jpg scan_box=488,1418,595,1513 size=700x621
2026-12-03 17:51:29 UTC  CROP  P15 P15_c01.jpg scan_box=596,1545,963,1752 size=700x395 on=G04
2026-12-03 17:51:30 UTC  CROP  P17 P17_c01.jpg scan_box=1180,1586,1655,1712 size=700x186
2026-12-03 17:51:30 UTC  CROP  P23 P23_c01.jpg scan_box=1029,2224,1448,2327 size=700x172
2026-12-03 17:52:44 UTC  CROP  P04 P04_c02.jpg scan_box=260,1398,380,1477 size=700x461 on=G03
2026-12-03 17:52:44 UTC  CROP  P18 P18_c01.jpg scan_box=1079,1733,1460,1833 size=700x184 on=G04
2026-12-03 17:53:20 UTC  READINGS  places=8 letters=8 seen_sha256=32b3c5bdcfe3c1d40b0e9e44ef3372a1d8f3ff78af634aa70cf667157b58c8ae
2026-12-03 18:07:55 UTC  APPLY  places=8 changed=6 page_sha256=527d399e10e2b230943a10f06f7f6c7ebc05c64e69f3fb82dc089e75b5254f01 answers_sha256=006f6d73fe2ce521d3efd27be420c9d93f87baae8472eff86a288c36ef60a6f9 unknown_commands=0
2026-12-03 18:07:56 UTC  DONE  all conditions hold
2026-12-03 18:08:46 UTC  DONE  all conditions hold
```
