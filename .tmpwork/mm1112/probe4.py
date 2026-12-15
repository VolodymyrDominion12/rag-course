import subprocess
def test(body, name):
    open('probe.mmd','w').write('stateDiagram-v2\n    [*] --> S1\n'+body+'\n')
    out = subprocess.run(['node','mmone.mjs','probe.mmd'],capture_output=True,text=True).stdout.strip()
    print(f'{name}: {out[:70]}')
tests = {
 'ascii_colon_nobr': '    S1 --> S2: "T > O or not fit, pop head"',
 'colon_eq':         '    S1 --> S2: "cur = [a1], T = l1"',
 'colon_simple':     '    S1 --> S2: "x: y"',
 'ascii_colon_only': '    S1 --> S2: "ab: c"',
}
for k,v in tests.items(): test(v,k)
