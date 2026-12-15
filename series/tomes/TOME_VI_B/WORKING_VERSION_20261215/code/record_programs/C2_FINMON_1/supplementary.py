"""Add two sources to the original receipt. The statement/proof chronology is separate."""
exec(open(__file__.replace('supplementary','sources')).read().replace("idx={r", "pkt.update({'E:FINMON:C:singleton-support-H2':'B-00909','E:FINMON:C:three-small-H2-zero':'B-00994'})\nidx={r").replace('==21','==23').replace("if __name__=='__main__':","if __name__=='__main__':").replace('RECEIPTS.tsv','EXTENDED.tsv'))
for k,(line,r) in lu.items():
 if pkt[k] in ['B-00909','B-00994']:
  print(k,r['proof'],ag.get(k,('',{}))[1].get('source',''))
