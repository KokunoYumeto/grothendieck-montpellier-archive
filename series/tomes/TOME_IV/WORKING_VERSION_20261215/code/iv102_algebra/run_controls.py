"""Run the unchanged mathematical functions of the C6 finite-control source.
The archived C6 result is preserved; this executable writes a separate current result.
"""
from pathlib import Path
import json
from datetime import datetime, timezone
import algebra_controls_core as c

def main():
    four=c.enumerate_common(4); five=c.enumerate_common(5)
    results={"four":c.control_four(four),"five":c.control_five(five)}
    out={"completed_utc":datetime.now(timezone.utc).isoformat(),"assertions_passed":c.CHECKS,"passed":True,"results":results}
    Path(__file__).with_name("CURRENT_RESULT.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps({"passed":True,"assertions_passed":c.CHECKS}))
if __name__=="__main__": main()
