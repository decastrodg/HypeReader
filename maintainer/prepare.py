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
    def link(item,label=None):
        label=label or item['asset']
        if owner:
            url=f'https://github.com/{owner}/HypeReader/releases/download/{item["tag"]}/{quote(item["asset"])}'
            return f'[{label}]({url})'
        return '`'+item['asset']+'`'
    text="""# HypeReader

Turn satellite and airborne imagery into packages you can explore on your phone.
Use **HypeReader Packager** on your computer to prepare the data, then open the
package in **HypeReader Mobile** to view the image, inspect spectra and use GPS.

## Downloads

Choose your platform. These are the current preview builds.

| Software | Platform | Version | Download |
| --- | --- | --- | --- |
"""
    labels={'executable':('Packager','Download for Windows'),
            'application_zip':('Packager','Download for Mac'),
            'debug_apk':('Mobile app','Download for Android')}
    for item in catalog['assets']:
        if item['group']=='current' and item['kind'] in labels:
            software,label=labels[item['kind']]
            text+=f'| {software} | {item["platform"]} | {item["version"]} | {link(item,label)} |\n'
    text+='| Mobile app | iPhone / iPad | 1.0.0 | Xcode installation; [instructions](docs/INSTALL.md#iphone--ipad) |\n'
    text+="""
**Android:** download the APK on your phone, open it and follow the installation prompts.

**Mac:** requires Apple Silicon and macOS 15 or newer.

**iPhone/iPad:** installation currently requires a Mac with Xcode. An App Store
or TestFlight download is not available yet.

[Installation and troubleshooting](docs/INSTALL.md) · [Supported datasets](docs/SUPPORTED_DATA.md) · [Build status](docs/STATUS.md)

## Use your data

1. Open your imagery in the desktop Packager and create a mobile package.
2. Copy the complete output folder to your phone.
3. Open the package folder in the mobile app and tap the image to inspect a spectrum.

## Source code

- [Packager: Windows and macOS](https://github.com/OWNER/HypeReader-Packager).
- [Mobile: Android and iOS](https://github.com/OWNER/HypeReader-Mobile).
- [Current source archives and developer files](docs/VERSIONS.md).

## Help

[Report a problem](https://github.com/OWNER/HypeReader/issues) with the app version,
operating system and steps to reproduce it.

## License

HypeReader source is MIT licensed. Third-party libraries and mission data retain
their own license terms.
""".replace('OWNER',owner or 'YOUR_GITHUB_NAME')
    (HUB/'README.md').write_text(text)
    versions='# Current downloads\n\nOnly the current versions are offered for download.\n\n| Platform | Version | File |\n| --- | --- | --- |\n'
    for item in catalog['assets']:
        if item['group']=='current':
            versions+=f'| {item["platform"]} | {item["version"]} | {link(item)} |\n'
    versions+='\nSource archives are for developers. The unsigned iOS archive is not an iPhone installer. See [installation instructions](INSTALL.md) and [build status](STATUS.md).\n\nUse the SHA256SUMS attached to the current release to check file integrity.\n'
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
    catalog['assets']=[i for i in catalog['assets'] if i['group']=='current' and i['kind']!='source_archive']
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
    for group in ['current']:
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
