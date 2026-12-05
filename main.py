import argparse,pathlib,re,sys

def audit(text):
    issues=[]
    for i,line in enumerate(text.splitlines(),1):
        s=line.strip()
        if re.match(r'-?\\s*uses:\\s*[^@]+@(main|master|latest)\\s*$',s): issues.append((i,'unpinned-action',s))
        if re.match(r'pull_request_target\\s*:',s): issues.append((i,'privileged-pull-request-trigger',s))
        if re.match(r'permissions:\\s*write-all\\s*$',s): issues.append((i,'write-all-permissions',s))
        if re.match(r'workflow_run\\s*:',s): issues.append((i,'workflow-run-trigger-review',s))
    return issues

def main():
    p=argparse.ArgumentParser();p.add_argument('path',type=pathlib.Path);a=p.parse_args()
    files=sorted(a.path.rglob('*.yml'))+sorted(a.path.rglob('*.yaml')) if a.path.is_dir() else [a.path]
    count=0
    for f in files:
        try: issues=audit(f.read_text(encoding='utf-8'));count+=len(issues)
        except (OSError,UnicodeError) as e: print(f'{f}: {e}',file=sys.stderr);continue
        for n,rule,line in issues: print(f'{f}:{n}: {rule}: {line}')
    print(f'{len(files)} file(s), {count} finding(s)');return 1 if count else 0
if __name__=='__main__': raise SystemExit(main())
