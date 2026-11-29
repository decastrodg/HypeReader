#!/usr/bin/env python3
"""Prepare local source snapshots and download pages. Never contacts GitHub."""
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


def related(root,owner):
    p=root/'README.md';text=p.read_text()
    start='<!-- related-repositories:start -->';end='<!-- related-repositories:end -->'
    if start in text:
        a=text.index(start);b=text.index(end,a)+len(end)
        text=text[:a]+text[b:]
    if owner:
        links=' | '.join(f'[{name}](https://github.com/{owner}/{name})' for name in ['HypeReader','HypeReader-Packager','HypeReader-Mobile'])
        text=text.rstrip()+'\n\n'+start+'\n'+links+'\n'+end+'\n'
    p.write_text(text.rstrip()+'\n')


def render(catalog):
    owner=catalog['owner']
    def link(item):
        if owner:
            url=f'https://github.com/{owner}/HypeReader/releases/download/{item["tag"]}/{quote(item["asset"])}'
            return f'[{item["asset"]}]({url})'
        return '`'+item['asset']+'`'
    text='''# HypeReader

Download the desktop Packager and native mobile viewers. Use the Packager to
convert supported original imagery, then open the exported package in the phone app.

## Current development downloads

These builds are previews. Choose your platform below. Files appear under
**Releases** when published; source-code ZIPs are for developers, not installers.

| Software | Platform | Version | Download / availability |
| --- | --- | --- | --- |
'''
    labels={'executable':'Packager','application_zip':'Packager','debug_apk':'Mobile app'}
    for item in catalog['assets']:
        if item['group']=='current' and item['kind'] in labels:
            text+=f'| {labels[item["kind"]]} | {item["platform"]} | {item["version"]} | {link(item)} |\n'
    ios_url=f'https://github.com/{owner}/HypeReader-Mobile/tree/main/ios' if owner else None
    ios_link=f'[Build from the iOS source]({ios_url})' if ios_url else 'Build from HypeReader-Mobile / ios'
    text+=f'| Mobile app | iPhone / iPad | 1.0.0 | {ios_link}; Apple signing required |\n'
    text+='''
**Android:** the current APK is debug signed. Its certificate differs from the
stored 1.2.1 build, so it cannot directly update that installation. Preserve your
existing app and data while arranging an appropriate migration.

**iPhone:** there is no directly installable IPA or TestFlight link yet. An
explicitly UNSIGNED archive is provided under developer files only; it cannot
be installed by downloading it on an iPhone.

The Windows build is unsigned and awaits a native Windows launch check. The Mac
ARM64 app targets macOS 15+; it is ad-hoc signed and not notarized. See the
[installation guide](docs/INSTALL.md) and [known limits](docs/STATUS.md).

## Versions and source

- [All available current and historical files](docs/VERSIONS.md).
- **HypeReader-Packager:** open-source Windows and Mac code in one repository.
- **HypeReader-Mobile:** open-source native Android and iOS code in one repository.
- [Supported input layouts](docs/SUPPORTED_DATA.md).

For scientific work, retain original data. MHC quantization is not lossless.
Wavelengths, calibration and coordinates must be valid for meaningful analysis.

## Report a problem

Use this repository's Issues tab. Include the software version, operating system,
source format and steps to reproduce the problem. Large/private satellite files
and signing credentials do not belong in an issue.

## License

HypeReader source is MIT licensed. Third-party libraries and mission data retain
their own license terms. This hub does not contain original satellite datasets.
'''
    if not owner:text='> Publication pending: the GitHub owner has not been configured. Listed filenames are prepared local assets.\n\n'+text
    (HUB/'README.md').write_text(text)
    versions='# Available versions\n\nOnly files actually available locally are listed. Older builds are archival, not the current recommended preview.\n\n'
    for group,title in [('current','Current previews and developer files'),('legacy','Historical archive')]:
        versions+='## '+title+'\n\n| Platform | Version | File | Status |\n| --- | --- | --- | --- |\n'
        for item in catalog['assets']:
            if item['group']==group:versions+=f'| {item["platform"]} | {item["version"]} | {link(item)} | {item["status"]} |\n'
        versions+='\n'
    if catalog.get('previous_preview_tags'):
        versions+='## Earlier preview snapshots\n\n'
        for tag in catalog['previous_preview_tags']:
            if owner:
                versions+=f'- [{tag}](https://github.com/{owner}/HypeReader/releases/tag/{tag})\n'
            else:
                versions+='- '+tag+'\n'
        versions+='\nEarlier preview files are preserved unchanged. Use the current preview for the latest source-repository fixes.\n\n'
    versions+='Use the SHA256SUMS attached to each release to check file integrity. An unversioned Windows build is explicitly labeled; no version is guessed. Historical binaries may retain older interfaces and branding.\n'
    (HUB/'docs').mkdir(exist_ok=True)
    (HUB/'docs/VERSIONS.md').write_text(versions)


def prepare(owner=None):
    config_path=BASE/'repositories.json'
    config=json.loads(config_path.read_text())
    owner=owner or config.get('owner')
    if owner and not re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?',owner):
        raise ValueError('Use a GitHub username or organization name, not a URL or token.')
    config['owner']=owner;config_path.write_text(json.dumps(config,indent=2)+'\n')
    catalog=json.loads((HUB/'releases.json').read_text())
    catalog['owner']=owner
    catalog['assets']=[i for i in catalog['assets'] if i['kind']!='source_archive']
    definitions=[('HypeReader-Packager','HypeReader-Packager-Source-1.4.0.zip','Windows / macOS source','1.4.0'),
                 ('HypeReader-Mobile','HypeReader-Mobile-Source-Android-1.2.2-iOS-1.0.0.zip','Android / iOS source','Android 1.2.2; iOS 1.0.0')]
    commits={}
    for name,filename,platform,version in definitions:
        root=BASE/name;related(root,owner)
        commits[name]=commit(root,'Prepare standalone open-source repository')
        target=BASE/'release-assets/current'/filename
        git(root,'archive','--format=zip','--prefix='+name+'/','--output',str(target),'HEAD')
        catalog['assets'].append({'asset':filename,'platform':platform,'version':version,'kind':'source_archive','group':'current','tag':catalog['current_tag'],
            'bytes':target.stat().st_size,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
            'status':('Open-source code, synthetic tests and preserved original paper resources; not an installer.' if (root/'validation/paper-release-resources.json').exists() else 'Open-source code and synthetic tests; not an installer.'),'source_commit':commits[name],'installable_iphone_file':False})
    (HUB/'releases.json').write_text(json.dumps(catalog,indent=2)+'\n')
    for group in ['current','legacy']:
        lines=[item['sha256']+'  '+item['asset'] for item in catalog['assets'] if item['group']==group]
        (BASE/'release-assets'/group/'SHA256SUMS').write_text('\n'.join(lines)+'\n')
    render(catalog);related(HUB,owner)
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
    print('Prepared three local Git repositories and',len(catalog['assets']),'release assets.')
    print('Owner:',config['owner'] or 'not configured; no GitHub changes made')
