# How the run worked: P78_08_78_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_08_78_041

Page: cote 78, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 08:23:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:08:40 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=21
2026-12-02 08:09:39 UTC  CROP  P01 P01_c01.jpg scan_box=1377,100,1497,153 size=700x309
2026-12-02 08:09:40 UTC  CROP  P04 P04_c01.jpg scan_box=1056,151,1565,226 size=700x103
2026-12-02 08:09:40 UTC  CROP  P05 P05_c01.jpg scan_box=1075,221,1163,263 size=700x334
2026-12-02 08:09:40 UTC  CROP  P07 P07_c01.jpg scan_box=1241,320,1538,386 size=700x156
2026-12-02 08:09:40 UTC  CROP  P08 P08_c01.jpg scan_box=350,553,664,632 size=700x176
2026-12-02 08:09:40 UTC  CROP  P09 P09_c01.jpg scan_box=276,681,466,738 size=700x210
2026-12-02 08:09:40 UTC  CROP  P11 P11_c01.jpg scan_box=274,1001,401,1055 size=700x298
2026-12-02 08:09:41 UTC  CROP  P12 P12_c01.jpg scan_box=800,993,863,1058 size=678x700
2026-12-02 08:09:41 UTC  CROP  P13 P13_c01.jpg scan_box=1263,1075,1325,1145 size=620x700
2026-12-02 08:10:25 UTC  CROP  P14 P14_c01.jpg scan_box=341,1196,428,1274 size=700x628
2026-12-02 08:10:25 UTC  CROP  P15 P15_c01.jpg scan_box=721,1145,823,1209 size=700x439
2026-12-02 08:10:25 UTC  CROP  P16 P16_c01.jpg scan_box=1515,1299,1605,1359 size=700x467
2026-12-02 08:10:25 UTC  CROP  P17 P17_c01.jpg scan_box=1097,1739,1155,1797 size=700x700
2026-12-02 08:10:26 UTC  CROP  P18 P18_c01.jpg scan_box=556,1844,668,1935 size=700x569
2026-12-02 08:10:26 UTC  CROP  P18 P18_c02.jpg scan_box=954,2265,1183,2329 size=700x196 on=G05
2026-12-02 08:10:26 UTC  CROP  P20 P20_c01.jpg scan_box=1253,1982,1642,2075 size=700x167
2026-12-02 08:10:26 UTC  CROP  P21 P21_c01.jpg scan_box=1135,2161,1664,2263 size=700x135
2026-12-02 08:10:26 UTC  CROP  P02 P02_c01.jpg scan_box=469,123,599,216 size=700x501 on=G01
2026-12-02 08:11:13 UTC  READINGS  places=16 letters=30 seen_sha256=441b24f524301c8aa4b9654135c3f25c5b02b535fd07e341126b03a19b8a634a
2026-12-02 08:13:29 UTC  APPLY  places=16 changed=8 page_sha256=12bca1087ac844ed0a4ac683dfafd539b57365245a097c6a118408da694ec71f answers_sha256=0b34a3e2084b2e68ce0ac625a345d58c564a0a05c2a6d3fe749b2f7c3d77ae2a unknown_commands=0
2026-12-02 08:13:30 UTC  DONE  all conditions hold
2026-12-02 08:16:32 UTC  APPLY  places=16 changed=8 page_sha256=4db25cbb67098b7a68a1ba17f5f784ad7183e05e6e51c9c174880198c94ec184 answers_sha256=f40124a5323b996ba8fd002de29435fc39ab1e41a9066e734216198832163728 unknown_commands=0
2026-12-02 08:16:32 UTC  DONE  all conditions hold
2026-12-02 08:19:00 UTC  APPLY  places=16 changed=8 page_sha256=4db25cbb67098b7a68a1ba17f5f784ad7183e05e6e51c9c174880198c94ec184 answers_sha256=3b969048811b2ae58d2656b35cb4240b5d1c0055b607c1a593ef545f81689af5 unknown_commands=0
2026-12-02 08:19:00 UTC  DONE  all conditions hold
2026-12-02 08:23:03 UTC  DONE  all conditions hold
```
