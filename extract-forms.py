#!/usr/bin/env python3
"""Re-pull the non-NEPF framework objects from a WCSD Walk src/index.html.
Usage: python3 extract-forms.py /path/to/index.html
Prints a FORMS array you can paste into wcsd-walk-frameworks.html."""
import sys
ids=["danielson","sor","reveal-math-walk","language-walk","teacher-clarity-walk","custom"]
def extract(src, idv):
    p=src.find('id:"%s"'%idv)
    if p<0: raise SystemExit("not found: "+idv)
    ob=src.rfind('{',0,p); depth=0; i=ob
    while i<len(src):
        c=src[i]
        if c=='{': depth+=1
        elif c=='}':
            depth-=1
            if depth==0: return src[ob:i+1]
        i+=1
    raise SystemExit("unbalanced braces: "+idv)
if __name__=="__main__":
    if len(sys.argv)<2:
        raise SystemExit("Usage: python3 extract-forms.py /path/to/index.html")
    src=open(sys.argv[1],encoding="utf-8",errors="replace").read()
    print("var FORMS = [\n"+",\n".join(extract(src,i) for i in ids)+"\n];")
