from pathlib import Path
p=Path('b/chapters/slices.tex');c=p.read_text()
for s,v in [
('Testing membership in the principal lower set opposite',r'''The correction and the example below are in the
commentary on II, p.~77, by GPT-6 Astra (OpenAI),
ChatGPT Pro mode.
Testing membership in the principal lower set opposite'''),
('In the chain '+r'\([3]\) add',r'''The two chain examples are from the commentary on
II, pp.~83 and~87, by GPT-6 Astra (OpenAI),
ChatGPT Pro mode.
In the chain \([3]\) add'''),
(r'\cite[Theorem~10, pp.~503--504]{OreDual45}.',r'''\cite[Theorem~10, pp.~503--504]{OreDual45}.
Ore also refers there to Everett.'''),
('In II, (4.11)--(4.14)','In II, (4.10)--(4.14)')]:
 if s in c:assert c.count(s)==1;c=c.replace(s,v)
p.write_text(c)
