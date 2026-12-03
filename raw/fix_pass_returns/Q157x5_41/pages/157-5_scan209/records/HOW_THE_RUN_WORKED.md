# How the run worked: Q157x5_41_157-5_209

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_41_157-5_209

Page: cote 157-5, scan 209. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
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
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:28 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=18
2026-12-03 15:51:17 UTC  CROP  P02 P02_c01.jpg scan_box=218,268,521,349 size=700x187
2026-12-03 15:51:18 UTC  CROP  P05 P05_c01.jpg scan_box=209,722,753,827 size=700x135
2026-12-03 15:51:18 UTC  CROP  P07 P07_c01.jpg scan_box=808,1110,957,1242 size=700x620
2026-12-03 15:51:18 UTC  CROP  P11 P11_c01.jpg scan_box=506,1613,820,1712 size=700x221
2026-12-03 15:51:19 UTC  CROP  P14 P14_c01.jpg scan_box=1235,1708,1654,1794 size=700x144
2026-12-03 15:51:19 UTC  CROP  P15 P15_c01.jpg scan_box=367,1935,582,2026 size=700x296 on=G04
2026-12-03 15:51:19 UTC  CROP  P17 P17_c01.jpg scan_box=913,1864,1580,1992 size=700x134
2026-12-03 15:51:19 UTC  CROP  P19 P19_c01.jpg scan_box=0,0,439,571 size=538x700
2026-12-03 15:51:20 UTC  CROP  P19 P19_c02.jpg scan_box=0,507,435,1078 size=533x700
2026-12-03 15:51:20 UTC  CROP  P19 P19_c03.jpg scan_box=0,1030,435,1621 size=515x700
2026-12-03 15:51:46 UTC  CROP  P19 P19_c04.jpg scan_box=0,1525,295,1813 size=700x683
2026-12-03 15:53:41 UTC  READINGS  places=8 letters=8 seen_sha256=e7754e196c7f29192704d41521d4756ae804e0f849d2dfd2555b57f352f98918
2026-12-03 15:57:02 UTC  CROP  X01 X01_c01.jpg scan_box=634,1102,913,1216 size=700x286 on=G03
2026-12-03 15:57:02 UTC  CROP  X02 X02_c01.jpg scan_box=916,1114,1558,1207 size=700x101 on=G03
2026-12-03 15:57:02 UTC  CROP  X03 X03_c01.jpg scan_box=834,1548,1234,1671 size=700x215 on=G03
2026-12-03 15:59:58 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 2 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-03 16:00:11 UTC  APPLY  places=8 changed=10 page_sha256=981a9948ae7eab9e7b28afc49cb75c116da65fece7df6db1f3ffd4c9498f1c64 answers_sha256=b90b03bed02e40d027aac7a99679dab8c8808ecb5af128a57d690b51b1108fdf unknown_commands=0
2026-12-03 16:00:11 UTC  DONE  all conditions hold
2026-12-03 16:00:45 UTC  DONE  all conditions hold
```
