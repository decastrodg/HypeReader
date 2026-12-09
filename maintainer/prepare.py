#!/usr/bin/env python3
"""Prepare public installer download pages. Private source repositories are untouched."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote

from verify import HUB, verify

BASE=HUB.parent


def git(root,*args,capture=False):
    result=subprocess.run(['git',*args],cwd=root,check=True,
                          stdout=subprocess.PIPE if capture else subprocess.DEVNULL,text=True)
    return result.stdout.strip() if capture else None


def commit(root,message):
    if not (root/'.git').exists():
        git(root,'init','-b','main')
        for key,value in [('user.name','HypeReader contributors'),('user.email','contributors@hypereader.invalid')]:
            if subprocess.run(['git','config','--get',key],cwd=root,stdout=subprocess.DEVNULL).returncode:
                git(root,'config',key,value)
    git(root,'add','.')
    # Preserve harmless imported trailing blank lines without changing application code.
    git(root,'-c','core.whitespace=-blank-at-eof','diff','--cached','--check')
    names=git(root,'ls-files',capture=True).splitlines()
    paper=root/'validation/paper-release-resources.json'
    preserved=json.loads(paper.read_text())['files'] if paper.exists() else {}
    for name in names:
        p=root/name
        entry=preserved.get(name)
        original=bool(entry and p.stat().st_size==entry['bytes'] and hashlib.sha256(p.read_bytes()).hexdigest()==entry['sha256'])
        if entry and not original:raise ValueError('Original paper resource changed: '+name)
        if p.suffix.lower() in {'.jks','.keystore','.p12','.p8','.mobileprovision'}:
            raise ValueError('Signing material staged as source: '+name)
        if p.suffix.lower() in {'.exe','.apk','.ipa','.zip'} and not original:
            raise ValueError('Binary staged as source: '+name)
        if p.stat().st_size>10*1024*1024 and not original:raise ValueError('Unexpectedly large source file: '+name)
        try:text=p.read_text()
        except UnicodeError:continue
        if str(Path.home()) in text:raise ValueError('Machine-specific path staged: '+name)
        if any(marker in text for marker in ['-----BEGIN '+'PRIVATE KEY-----','-----BEGIN '+'RSA PRIVATE KEY-----','-----BEGIN '+'EC PRIVATE KEY-----']):
            raise ValueError('Private signing material staged: '+name)
    if subprocess.run(['git','diff','--cached','--quiet'],cwd=root).returncode:
        git(root,'commit','-m',message)
    return git(root,'rev-parse','HEAD',capture=True)


def render(catalog):
    """Refresh version links without overwriting the maintained user-facing guide/tutorial text."""
    readme=HUB/'README.md'
    text=readme.read_text()
    for item in catalog['assets']:
        if item['group'] != 'current':continue
        name=item['asset']
        url=f'https://github.com/{catalog["owner"]}/HypeReader/releases/download/{item["tag"]}/{quote(name)}'
        if item['kind']=='documentation_pdf':continue
        pattern=r'https://github\.com/[^/]+/HypeReader/releases/download/[^/)]+/HypeReader-'+('Packager-' if item['kind'] in {'executable','application_zip'} else 'Mobile-' if item['kind']=='debug_apk' else 'iOS-')+r'[^)\s]+'+('\.exe' if item['kind']=='executable' else '\.apk' if item['kind']=='debug_apk' else '\.zip')
        # Platform-specific endings prevent replacing another platform's URL.
        if item['kind']=='application_zip':pattern=pattern.replace(r'[^)\s]+\.zip',r'[^)\s]+macOS[^)\s]*\.zip')
        text=re.sub(pattern,url,text)
    readme.write_text(text)
    rows='# Current downloads\n\n| Platform | Version | File |\n| --- | --- | --- |\n'
    for item in catalog['assets']:
        if item['group']=='current':
            url=f'https://github.com/{catalog["owner"]}/HypeReader/releases/download/{item["tag"]}/{quote(item["asset"])}'
            rows+=f'| {item["platform"]} | {item["version"]} | [{item["asset"]}]({url}) |\n'
    (HUB/'docs/VERSIONS.md').write_text(rows)


def prepare(owner=None):
    config_path=BASE/'repositories.json'
    config=json.loads(config_path.read_text())
    owner=owner or config.get('owner')
    if owner and not re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?',owner):
        raise ValueError('Use a GitHub username or organization name, not a URL or token.')
    config['owner']=owner;config_path.write_text(json.dumps(config,indent=2)+'\n')
    catalog=json.loads((HUB/'releases.json').read_text())
    catalog['owner']=owner
    commits=json.loads((BASE/'prepared-commits.json').read_text()) if (BASE/'prepared-commits.json').exists() else {}
    verify(assets=BASE/'release-assets')
    (HUB/'releases.json').write_text(json.dumps(catalog,indent=2)+'\n')
    for group in ['current']:
        lines=[item['sha256']+'  '+item['asset'] for item in catalog['assets'] if item['group']==group]
        (BASE/'release-assets'/group/'SHA256SUMS').write_text('\n'.join(lines)+'\n')
    render(catalog)
    verify(workspace=True,assets=BASE/'release-assets')
    commits['HypeReader']=commit(HUB,'Prepare user downloads, guides and version catalog')
    (BASE/'prepared-commits.json').write_text(json.dumps(commits,indent=2)+'\n')
    return config,catalog


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--owner')
    args=p.parse_args()
    config,catalog=prepare(args.owner)
    print('Prepared public download catalog and',len(catalog['assets']),'application files.')
    print('Owner:',config['owner'] or 'not configured; no GitHub changes made')
