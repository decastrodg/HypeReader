#!/usr/bin/env python3
"""Validate release metadata, optionally checking local assets and sibling repos."""
import argparse
import hashlib
import json
from pathlib import Path

HUB=Path(__file__).resolve().parents[1]


def verify(workspace=False, assets=None):
    catalog=json.loads((HUB/'releases.json').read_text())
    seen=set()
    for item in catalog['assets']:
        if item['group'] != 'current':
            raise ValueError('Only current downloads may appear in the public catalog.')
        if item.get('kind') not in {'executable','application_zip','debug_apk','unsigned_device_archive','documentation_pdf','documentation_latex'}:
            raise ValueError('Only application builds and the user guide may be public; keep application source private.')
        expected_tag=catalog['current_tag']
        if item['tag']!=expected_tag:
            raise ValueError('Asset points to an unexpected release tag.')
        name=item['asset']
        if Path(name).name!=name or name in {'.','..'}:
            raise ValueError('Release asset must be a basename: '+name)
        if item['kind']=='documentation_pdf' and name!='HypeReader_User_Guide.pdf':
            raise ValueError('Unexpected documentation PDF.')
        if item['kind']=='documentation_latex' and name!='HypeReader_User_Guide_Overleaf.zip':
            raise ValueError('Unexpected documentation project.')
        key=(item['group'],name)
        if key in seen:raise ValueError('Duplicate release asset: '+name)
        seen.add(key)
        if len(item['sha256'])!=64 or any(c not in '0123456789abcdef' for c in item['sha256']):
            raise ValueError('Invalid checksum: '+name)
        if not 0<item['bytes']<2*1024**3:raise ValueError('Invalid release size: '+name)
        if item.get('installable_iphone_file'):
            raise ValueError('No signed iPhone installer has been validated for this catalog.')
        if assets is not None:
            file=assets/item['group']/name
            if item['kind']=='documentation_latex':
                import zipfile
                with zipfile.ZipFile(file) as archive:
                    for entry in archive.infolist():
                        path=Path(entry.filename)
                        if path.is_absolute() or '..' in path.parts or path.suffix.lower() not in {'.tex','.pdf','.png','.jpg','.txt','.json'}:
                            raise ValueError('Application source or unsafe entry in guide project: '+entry.filename)
            if file.stat().st_size!=item['bytes'] or hashlib.sha256(file.read_bytes()).hexdigest()!=item['sha256']:
                raise ValueError('Asset does not match catalog: '+name)
    if workspace:
        manifests=[]
        for name in ['HypeReader-Packager','HypeReader-Mobile']:
            root=HUB.parent/name
            data=json.loads((root/'validation/fixture-manifest.json').read_text())
            for path,digest in data['files'].items():
                if hashlib.sha256((root/'validation/fixtures'/path).read_bytes()).hexdigest()!=digest:
                    raise ValueError('Fixture mismatch in '+name+': '+path)
            manifests.append((data['contract_version'],data['files']))
        if manifests[0]!=manifests[1]:raise ValueError('The two source repositories disagree on the package contract.')
    return catalog


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace',action='store_true')
    parser.add_argument('--assets',type=Path)
    args=parser.parse_args()
    data=verify(args.workspace,args.assets)
    print('PASS:',len(data['assets']),'catalog entries; selected checks verified.')
