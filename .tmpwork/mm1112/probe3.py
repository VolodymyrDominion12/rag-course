import subprocess
def test(body, name):
    open('probe.mmd','w').write('stateDiagram-v2\n    [*] --> S1\n'+body+'\n')
    out = subprocess.run(['node','mmone.mjs','probe.mmd'],capture_output=True,text=True).stdout.strip()
    print(f'{name}: {out[:70]}')
tests = {
 'colon_no_br':      '    S1 --> S2: "ab: c"',
 'colon_with_br':    '    S1 --> S2: "ab: c<br/>d"',
 'ascii_colon_br':   '    S1 --> S2: "T > O or not fit:<br/>pop head, T -= l_head + s"',
 'cyr_br_no_colon':  '    S1 --> S2: "T > O або не влазе<br/>pop голову, T -= l_head + s"',
}
for k,v in tests.items(): test(v,k)
