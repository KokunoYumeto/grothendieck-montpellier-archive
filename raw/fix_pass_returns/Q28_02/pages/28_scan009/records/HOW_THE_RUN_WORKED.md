# How the run worked: Q28_02_28_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q28_02_28_009

Page: cote 28, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:33 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-03 15:30:36 UTC  CROP  P01 P01_c01.jpg scan_box=428,22,843,129 size=700x180
2026-12-03 15:30:37 UTC  CROP  P02 P02_c01.jpg scan_box=466,58,570,128 size=700x471
2026-12-03 15:30:37 UTC  CROP  P04 P04_c01.jpg scan_box=1290,67,1626,168 size=700x210
2026-12-03 15:30:37 UTC  CROP  P04 P04_c02.jpg scan_box=307,137,704,222 size=700x150
2026-12-03 15:30:37 UTC  CROP  P05 P05_c01.jpg scan_box=1042,146,1270,234 size=700x270
2026-12-03 15:30:38 UTC  CROP  P07 P07_c01.jpg scan_box=872,359,1442,442 size=700x102
2026-12-03 15:30:38 UTC  CROP  P09 P09_c01.jpg scan_box=324,719,1234,846 size=700x98
2026-12-03 15:30:38 UTC  CROP  P09 P09_c02.jpg scan_box=608,844,984,957 size=700x210
2026-12-03 15:30:39 UTC  CROP  P10 P10_c01.jpg scan_box=747,974,908,1021 size=700x204
2026-12-03 15:30:39 UTC  CROP  P11 P11_c01.jpg scan_box=314,1057,422,1155 size=700x635
2026-12-03 15:30:39 UTC  CROP  P13 P13_c01.jpg scan_box=715,1172,1079,1251 size=700x152
2026-12-03 15:30:40 UTC  CROP  P13 P13_c02.jpg scan_box=1032,1280,1331,1440 size=700x375
2026-12-03 15:30:40 UTC  CROP  P14 P14_c01.jpg scan_box=500,1445,952,1546 size=700x156
2026-12-03 15:30:40 UTC  CROP  P14 P14_c02.jpg scan_box=819,1543,1495,1705 size=700x168
2026-12-03 15:30:40 UTC  CROP  P15 P15_c01.jpg scan_box=398,1709,865,1818 size=700x163
2026-12-03 15:30:41 UTC  CROP  P15 P15_c02.jpg scan_box=979,1813,1266,1973 size=700x390
2026-12-03 15:30:41 UTC  CROP  P17 P17_c01.jpg scan_box=1102,2006,1276,2079 size=700x294
2026-12-03 15:30:41 UTC  CROP  P19 P19_c01.jpg scan_box=1312,1800,1645,2008 size=700x437 on=G05
2026-12-03 15:32:04 UTC  READINGS  places=13 letters=24 seen_sha256=5b904af2e386845cb660dc24dab9690151a3f79ca30334ef8c8107f73fabcf92
2026-12-03 15:33:40 UTC  CROP  P09 P09_c03.jpg scan_box=488,733,604,911 size=456x700
2026-12-03 15:35:16 UTC  APPLY  places=13 changed=8 page_sha256=bc76a11087f2cda2383b076734c4a66c5ff5faabfd8993fc77920ffbd89adf74 answers_sha256=4e4a8985fbb478778d6cc0c0201ea49c715876215cc63baa7c076bfbb10c9119 unknown_commands=1
2026-12-03 15:35:16 UTC  DONE  all conditions hold
2026-12-03 15:36:17 UTC  APPLY  places=13 changed=8 page_sha256=77b86897c0eefbc2ba8b7dfef0012ad472609032b64d13baba44dd248635bbca answers_sha256=ae31c986e82fa9f850d96b792d70b08f219fd53d50a95874663993cea8e2cf96 unknown_commands=0
2026-12-03 15:36:17 UTC  DONE  all conditions hold
2026-12-03 15:48:41 UTC  APPLY  places=13 changed=8 page_sha256=77b86897c0eefbc2ba8b7dfef0012ad472609032b64d13baba44dd248635bbca answers_sha256=f4dd9452e0f4f378eebdea4ccfdd4de176804e105e7dc1220be70895e42d0b45 unknown_commands=0
2026-12-03 15:48:41 UTC  DONE  all conditions hold
2026-12-03 16:03:30 UTC  DONE  all conditions hold
```
