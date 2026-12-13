"""Format mathematical expressions in this reviewer's newly written prose.

Historical source statements, source check fields and archived receipts are not
changed. The replacements only add conventional LaTeX notation.
"""
import re

FORMULAS = {
 'Psi3':r'\Psi_3','Psi4':r'\Psi_4','Psi5':r'\Psi_5','Psi6':r'\Psi_6',
 'd=1,2':r'd=1,2','p,2p or4':r'p,2p,4',
 'p,2p or 4':r'p,2p,4', 'n 15,m 3':r'n=15,\ m=3',
 'Q':r'\mathbb Q','U':r'U','N':r'N',
 'm':r'm','n':r'n',
 '15 to3=120 and8 to4=8':r'15\longrightarrow3:\ 120,\qquad8\longrightarrow4:\ 8',
 '15 to 3=120 and 8 to 4=8':r'15\longrightarrow3:\ 120,\qquad8\longrightarrow4:\ 8',
 '-I':r'-I','q-invariance':r'q\text{-invariance}',
 'Q[epsilon]/epsilon²':r'\mathbb Q[\epsilon]/(\epsilon^2)',
 'Q[epsilon]/epsilon^2':r'\mathbb Q[\epsilon]/(\epsilon^2)',
 'Q[epsilon]/epsilon²':r'\mathbb Q[\epsilon]/(\epsilon^2)',
 'F5[epsilon]/epsilon^2':r'\mathbb F_5[\epsilon]/(\epsilon^2)',
 'Q×Q':r'\mathbb Q\times\mathbb Q',
 'T^j+T^-j':r'T^j+T^{-j}', 'U=T+T^-1':r'U=T+T^{-1}',
 'T^n-1':r'T^n-1','T^m-1':r'T^m-1','T-1':r'T-1','T+1':r'T+1',
 'F3(alpha)=epsilon':r'F_3(\alpha)=\epsilon',
 'alpha=-1+epsilon':r'\alpha=-1+\epsilon',
 'b0=b1=1':r'b_0=b_1=1', 't^2+t-1':r't^2+t-1',
 '1,t,t^(n-1)':r'1,t,t^{n-1}', '1,t,t^{n−1}':r'1,t,t^{n-1}',
 'z↦1−z':r'z\mapsto1-z', 'z²−z':r'z^2-z', '2o=1':r'2o=1',
 'G/N to G/H':r'G/N\longrightarrow G/H',
 'G/P_H to G/K_H':r'G/P_H\longrightarrow G/K_H',
 'g phi identified with g':r'g\phi\longleftrightarrow g',
 'gk P_H':r'gkP_H', 'H=N':r'H=N',
 'SL2/± to Ad(SL2)':r'\operatorname{SL}_2/\{\pm I\}\longrightarrow\operatorname{Ad}(\operatorname{SL}_2)',
 'R0R1=X,R1R2=Y':r'R_0R_1=X,\ R_1R_2=Y',
 'R0R2=XY':r'R_0R_2=XY',
 'p=2,n=2m':r'p=2,\ n=2m',
 'M(v)':r'M(v)', 'M(w)':r'M(w)', 'Av':r'Av',
 '(F_d)':r'(F_d)', 'F_d':r'F_d', 'F_n':r'F_n', 'Psi_n':r'\Psi_n',
 '1+ell0':r'1+\ell_0', 'b=epsilon':r'b=\epsilon',
 'm>=1':r'm\ge1', 'm≥1':r'm\ge1', 'm=1':r'm=1',
 'm>2':r'm>2', 'm>1':r'm>1',
 'p=2':r'p=2', 'p=3':r'p=3',
 'N=9':r'N=9', 'N=15':r'N=15', 'n15,m3':r'n=15,\ m=3',
 'phi(n)/2':r'\varphi(n)/2',
 '6,9,9,15,15,15,15,9,9':r'6,9,9,15,15,15,15,9,9',
 '1,7,21,56,63,8':r'1,7,21,56,63,8',
 '96/48/24':r'96,48,24', '1440/720':r'1440,720',
 '25/75/25':r'25,75,25',
 'mu_n':r'\mu_n', 'mu2':r'\mu_2', 'mu5':r'\mu_5',
 'SL2':r'\operatorname{SL}_2', 'PGL2(K)':r'\operatorname{PGL}_2(K)',
 'PSL':r'\operatorname{PSL}_2',
 'S4':r'\mathfrak S_4','S3':r'\mathfrak S_3','S5':r'\mathfrak S_5',
 'V4':r'V_4','V0':r'V_0','V1':r'V_1','C3':r'C_3',
 'F5-algebra':r'\mathbb F_5\text{-algebra}',
 'F4':r'\mathbb F_4','F5':r'\mathbb F_5','Fp':r'\mathbb F_p',
 'R0R1':r'R_0R_1','R1R2':r'R_1R_2','R0R2':r'R_0R_2',
}

def mathify(text):
    # Existing mathematics and literal source identifiers are immutable spans.
    chunks=re.split(r'(\\\(.*?\\\)|\\\[.*?\\\]|`[^`]*`)',text,flags=re.S)
    keys=sorted(FORMULAS,key=len,reverse=True)
    pattern=re.compile('|'.join(r'(?<![A-Za-z0-9_])'+re.escape(x)+r'(?![A-Za-z0-9_])' for x in keys))
    for i in range(0,len(chunks),2):
        chunks[i]=re.sub(r'(?<!Psi)(?<=[a-z])(?=[0-9])',' ',chunks[i])
        chunks[i]=pattern.sub(lambda m:'\\('+FORMULAS[m.group()]+'\\)',chunks[i])
    return ''.join(chunks)
