"""Generate explicit Unicode-to-LaTeX mappings for the available Type 1 fonts."""
from pathlib import Path
import unicodedata as ud
accent={0x301:"'",0x300:chr(96),0x302:'^',0x308:'"',0x303:'~',0x327:'c',0x30c:'v',0x30b:'H',0x304:'=',0x307:'.',0x306:'u',0x328:'k',0x30a:'r'}
d={'œ':r'\oe{}','Œ':r'\OE{}','æ':r'\ae{}','Æ':r'\AE{}','ø':r'\o{}','Ø':r'\O{}','ß':r'\ss{}','ł':r'\l{}','Ł':r'\L{}','ı':r'\i{}','–':'--','—':'---','’':"'",'‘':chr(96),'“':chr(96)*2,'”':"''",'…':r'\ldots{}',' ':'~',' ':r'\,','«':r'\guillemotleft{}','»':r'\guillemotright{}','′':r'\ensuremath{\prime}','≤':r'\ensuremath{\leq}','≥':r'\ensuremath{\geq}','≠':r'\ensuremath{\ne}','∞':r'\ensuremath{\infty}','→':r'\ensuremath{\to}','↦':r'\ensuremath{\mapsto}','₀':r'\ensuremath{{}_0}','₁':r'\ensuremath{{}_1}','²':r'\ensuremath{{}^2}','³':r'\ensuremath{{}^3}','×':r'\ensuremath{\times}','−':r'\ensuremath{-}','π':r'\ensuremath{\pi}','Δ':r'\ensuremath{\Delta}','⊗':r'\ensuremath{\otimes}'}
symbols={'⋯':r'\cdots','ℚ':r'\mathbb Q','ℤ':r'\mathbb Z','∨':r'\vee','⊕':r'\oplus','φ':r'\varphi','κ':r'\kappa','Λ':r'\Lambda','⊣':r'\dashv','β':r'\beta','ξ':r'\xi'}
for c,x in symbols.items():d[c]=r'\ensuremath{'+x+'}'
for chars, vals, op in [('₀₁₂₃₄₅₆₇₈₉ᵣ','0123456789r','_'),('⁰¹²³⁴⁵⁶⁷⁸⁹ᵀʷ⁻⁺','0123456789Tw-+','^')]:
 for c,x in zip(chars,vals):d[c]=r'\ensuremath{{}'+op+'{'+x+'}}'
for i in range(0xc0,0x250):
 c=chr(i);n=ud.normalize('NFD',c)
 if len(n)==2 and n[0].isascii() and ord(n[1]) in accent:
  a=accent[ord(n[1])]; base=n[0]
  if base=='i' and a not in ['c','k']:base=r'\i'
  d[c]=chr(92)+a+'{'+base+'}'
p=Path('work/book-characters.sty')
p.write_text('\\ProvidesPackage{book-characters}[2026/12/04 French, English and mathematical characters]\\n'.replace('\\n','\n')+'\\RequirePackage{newunicodechar}\n'+''.join('\\newunicodechar{'+c+'}{'+v+'}\n' for c,v in d.items())+'\\endinput\n')
