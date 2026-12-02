from motives_patchlib import *
k='10_scan136:4-4';s=pending[k]['en'][0].replace(r'\begin{tikzpicture}',r'\inserted{affine}\figure{\begin{tikzpicture}');block(k,[s])
k='10_scan136:6-6';s=pending[k]['en'][0].replace(r'\end{tikzpicture}',r'\end{tikzpicture}}').replace(r'coc\deleted{c}omplete',r'c\deleted{i}oc\deleted{c}omplete').replace('vanishing at $e$','vanishing at $e_G$').replace(r'\begin{tikzpicture}',r'\inserted{$\handwritten{\geq\unsure{\deleted{2}1|\deleted{0}1|\deleted{1}2|1}}$}\figure{\begin{tikzpicture}');block(k,[s])
k='10_scan136:8-8';s=pending[k]['en'][0].replace(r'\end{tikzpicture}',r'\end{tikzpicture}}').replace(r'\deleted{\unsure{s|x}}',r'\deleted{e}').replace(r'\deleted{identically zero}',r'\deleted{identically zero\unsure{.|,}}').replace(r'var\rlap{a}i\rlap{a}ibles',r'var\unsure{\deleted{a}i\deleted{i}a|\deleted{i}a\deleted{a}i|\deleted{a}i\deleted{a}i}bles').replace(r'\margin{\figure{',r'\margin{\handwritten{Characteristic $\unsure{k|h}>0$ !}\figure{');block(k,[s])
fr('10_scan136:10-10',('Si $G$ est de type fini sur','If $G$ is of finite type over'),('de car','of characteristic'))
block('10_scan136:12-18',[
r"\end{tikzpicture}}, I think that \deleted{as soon as one replaces one of the variables in it by $1$, but then, making all} this must entai\deleted{t}l that \deleted{the identity of} $G$ is \deleted{an isolated point, hence, \deleted{if $G$ is a}",
r"\deleted{the arguments except one} as $G$ is a group, that",
r"\deleted{group, that} $G$ is finite over $k$. \deleted{In in the general case, that $G$ is profinite}",
r"\deleted{over $k$.} If $G$ is commutative (i.e. $\handwritten{\Delta}_{A}$ commutative), then the Cartier dual",
r"of $A$ must be purely infinitesimal, i.e. $G$ must be unipotent (and",
r"conversely). One can conjecture that \deleted{the con} the condition in question,",
r"for $G$ of finite type not necessarily commutative, is equivalent to $G$ finite unipotent.}\figure{\begin{tikzpicture}[x=1cm,y=1cm]"
])
# Avoid replacement artefacts in the word question and in the last finite-type clause.
k='10_scan136:25-25';block(k,[pending[k]['fr'][0]])
e('10_scan137:5',(r'\unsure{\rlap{m}finite|finite|mini}',r'\deleted{\unsure{d|o}}finite'),(r'\rlap{\(M\)}',r'\deleted{M}'))
fr('10_scan137:7-7',('Ceci montre que la conjecture de locale trivialité','This shows that the conjecture of local triviality'),(r's\unsure{\deleted{u}o\deleted{\unsure{r|n}}u|\deleted{o}u\deleted{u}r}levée',r'r\unsure{\deleted{u}a\deleted{\unsure{r|n}}i|\deleted{o}u\deleted{u}r}sed'),('dans mes notes sur les','in my notes on'),('-catégories marche si la bialgèbre','-categories works if the bialgebra'),(r'en\deleted{f}visag\unsure{ë|\deleted{u}e}e',r'en\deleted{f}visag\unsure{e|\deleted{u}e}d'),('est finie sur','is finite over'),('et sa duale est cocomplète','and its dual is cocomplete'))
e('10_scan162:6',('antiendomorphism','antiautomorphism'))
save()
