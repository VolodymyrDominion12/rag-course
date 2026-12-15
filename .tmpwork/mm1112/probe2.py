import subprocess
def test(body, name):
    open('probe.mmd','w').write('stateDiagram-v2\n    [*] --> S1\n'+body+'\n')
    out = subprocess.run(['node','mmone.mjs','probe.mmd'],capture_output=True,text=True).stdout.strip()
    print(f'{name}: {out[:60]}')
tests = {
 'A_no_colon_in_label': '    S1 --> S2: "T > O або не влазе<br/>pop голову"',
 'B_dash_then_colon':   '    S1 --> S2: "a - b: c<br/>d"',
 'C_comma_then_colon':  '    S1 --> S2: "a, b: c<br/>d"',
 'D_colon_only':        '    S1 --> S2: "ab: c<br/>d"',
 'E_no_br_no_colon':    '    S1 --> S2: "a, T -= l_head + s"',
 'F_minus_eq':          '    S1 --> S2: "T -= l_head + s"',
 'G_full_fixed':        '    S1 --> S2: "T > O або не влазе<br/>pop голову, T -= l_head + s"',
}
for k,v in tests.items(): test(v,k)
