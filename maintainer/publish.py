#!/usr/bin/env python3
"""Manually create the three public repositories and attach the reviewed builds."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

from prepare import BASE, HUB, prepare, git
from verify import verify


def gh(*args,capture=False,check=True):
    return subprocess.run(['gh',*args],check=check,text=True,
                          stdout=subprocess.PIPE if capture else None,
                          stderr=subprocess.PIPE if capture else None)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--owner',help='GitHub username or organization; no password/token arguments')
    modes=parser.add_mutually_exclusive_group()
    modes.add_argument('--prepare-only',action='store_true',help='Local snapshots and documentation only')
    modes.add_argument('--publish',action='store_true',help='Create public repositories, push source and publish preview/legacy releases')
    args=parser.parse_args()
    if not args.prepare_only and not args.publish:
        data=verify(workspace=True,assets=BASE/'release-assets')
        print('Verified local files. No remote action taken.')
        print('To prepare owner-specific links: --owner YOUR_GITHUB_NAME --prepare-only')
        print('To publish after review and gh auth login: --owner YOUR_GITHUB_NAME --publish')
        return 0
    # Never stage unrelated maintainer edits into a public push.
    for name in ['HypeReader','HypeReader-Packager','HypeReader-Mobile']:
        root=BASE/name
        if (root/'.git').exists() and git(root,'status','--porcelain',capture=True):
            raise RuntimeError('Review and commit local changes before preparing publication: '+name)
    config,catalog=prepare(args.owner)
    if args.prepare_only:
        print('Local preparation complete; no GitHub changes made.')
        return 0
    owner=config.get('owner')
    if not owner:raise RuntimeError('GitHub owner is required before publishing.')
    if not shutil.which('gh'):raise RuntimeError('Install GitHub CLI and run gh auth login first; never put tokens in this repository.')
    gh('auth','status','--hostname','github.com')
    actor=gh('api','user','--jq','.login',capture=True).stdout.strip()
    owner_type=gh('api','users/'+owner,'--jq','.type',capture=True).stdout.strip()
    if owner_type=='User' and actor.casefold()!=owner.casefold():
        raise RuntimeError('GitHub is signed in as '+actor+', but the requested owner is '+owner+'. No repositories were created.')
    # Refuse all existing names before creating anything; never overwrite an existing project.
    for item in config['repositories']:
        full=owner+'/'+item['name']
        result=gh('api','repos/'+full,capture=True,check=False)
        if result.returncode==0:raise RuntimeError('Repository already exists; no overwrite attempted: '+full)
        if '404' not in result.stderr:raise RuntimeError('Cannot establish whether repository is available: '+full+'\n'+result.stderr)
    state={'owner':owner,'created_repositories':[],'published_releases':[]}
    state_file=BASE/'publication-result.json'
    for item in config['repositories']:
        full=owner+'/'+item['name']
        gh('repo','create',full,'--public','--description',item['description'],
           '--source',str(BASE/item['path']),'--remote','origin','--push')
        state['created_repositories'].append('https://github.com/'+full)
        state_file.write_text(json.dumps(state,indent=2)+'\n')
    for group,tag,title,notes in [
        ('legacy',catalog['legacy_tag'],'Older HypeReader builds - archive only','LEGACY_RELEASE_NOTES.md'),
        ('current',catalog['current_tag'],'HypeReader development downloads - 2026-11-29','CURRENT_RELEASE_NOTES.md')]:
        folder=BASE/'release-assets'/group
        files=[folder/i['asset'] for i in catalog['assets'] if i['group']==group]+[folder/'SHA256SUMS']
        gh('release','create',tag,'--repo',owner+'/HypeReader','--target','main','--prerelease',
           '--latest=false','--title',title,'--notes-file',str(HUB/'maintainer'/notes),*[str(f) for f in files])
        state['published_releases'].append('https://github.com/'+owner+'/HypeReader/releases/tag/'+tag)
        state_file.write_text(json.dumps(state,indent=2)+'\n')
    print('Published the three repositories and both preview/archive releases. See publication-result.json.')
    return 0


if __name__=='__main__':
    try:raise SystemExit(main())
    except (RuntimeError,ValueError,subprocess.CalledProcessError) as error:
        print(str(error),file=sys.stderr)
        raise SystemExit(1)
