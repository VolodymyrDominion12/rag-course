import re, subprocess, json
src = open('../orig.mmd').read().split('\n')
def test(lines, name):
    open('probe.mmd','w').write('\n'.join(lines)+'\n')
    out = subprocess.run(['node','mmone.mjs','probe.mmd'],capture_output=True,text=True).stdout.strip()
    print(f'{name}: {out}')
for i,l in enumerate(src):
    if ':' in l and '-->' in l:
        # count colons after the transition arrow colon
        pass
# Test each line individually by building a minimal diagram with only that transition
header = ['stateDiagram-v2','    [*] --> Empty']
for i,l in enumerate(src):
    if '-->' in l and l.strip().startswith('Empty') or (l and 'Filling --> Filling' in l) or ('Draining --> Draining' in l):
        test(header + [l.replace('Empty','S1').replace('Filling','S2').replace('Draining','S3')], f'line{i+1}')
