import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

import verify


class ReleaseCatalogTest(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.original_hub=verify.HUB
        self.addCleanup(setattr,verify,'HUB',self.original_hub)
        verify.HUB=self.root
        self.bytes=b'controlled test artifact'
        self.catalog={'current_tag':'preview-test','legacy_tag':'archive-test','assets':[
            {'asset':'example.apk','kind':'debug_apk','group':'current','tag':'preview-test',
             'bytes':len(self.bytes),'sha256':hashlib.sha256(self.bytes).hexdigest(),
             'installable_iphone_file':False}]}
        folder=self.root/'assets/current';folder.mkdir(parents=True)
        (folder/'example.apk').write_bytes(self.bytes)

    def save(self,value):
        (self.root/'releases.json').write_text(json.dumps(value))

    def test_matching_asset_is_accepted(self):
        self.save(self.catalog)
        self.assertEqual(verify.verify(assets=self.root/'assets'),self.catalog)

    def test_unsigned_ios_build_is_allowed_but_cannot_claim_to_be_installer(self):
        data=copy.deepcopy(self.catalog)
        item=data['assets'][0]
        item.update(asset='HypeReader-iOS-UNSIGNED.zip',kind='unsigned_device_archive',platform='iPhone / iPad')
        (self.root/'assets/current'/item['asset']).write_bytes(self.bytes)
        self.save(data)
        self.assertEqual(verify.verify(assets=self.root/'assets'),data)
        item['installable_iphone_file']=True
        self.save(data)
        with self.assertRaises(ValueError):verify.verify()

    def test_modified_asset_fails_integrity_check(self):
        self.save(self.catalog)
        (self.root/'assets/current/example.apk').write_bytes(b'modified')
        with self.assertRaises(ValueError):verify.verify(assets=self.root/'assets')

    def test_invalid_publication_metadata_is_rejected(self):
        changes=[{'kind':'source_archive'},{'group':'legacy'},{'group':'../../outside'},{'asset':'../outside.apk'},
                 {'tag':'unexpected-release'},{'sha256':'not-a-checksum'},
                 {'installable_iphone_file':True},{'bytes':2*1024**3}]
        for change in changes:
            with self.subTest(change=change):
                data=copy.deepcopy(self.catalog);data['assets'][0].update(change)
                self.save(data)
                with self.assertRaises(ValueError):verify.verify()

    def test_public_guide_is_pdf_only(self):
        data=copy.deepcopy(self.catalog); item=data['assets'][0]
        item.update(asset='hypereader_guide.pdf',kind='documentation_pdf')
        (self.root/'assets/current'/item['asset']).write_bytes(self.bytes)
        self.save(data)
        self.assertEqual(verify.verify(assets=self.root/'assets'),data)
        for changes in [dict(asset='other.pdf'),dict(asset='HypeReader_User_Guide_Overleaf.zip',kind='documentation_latex')]:
            item.update(changes);self.save(data)
            with self.assertRaises(ValueError):verify.verify()

    def test_duplicate_asset_is_rejected(self):
        data=copy.deepcopy(self.catalog);data['assets']*=2
        self.save(data)
        with self.assertRaises(ValueError):verify.verify()

    def test_approved_demo_is_accepted_without_allowing_arbitrary_zip_files(self):
        data=copy.deepcopy(self.catalog);item=data['assets'][0]
        item.update(asset='HypeReader-Cuprite-demo-v2.zip',kind='sample_package')
        (self.root/'assets/current'/item['asset']).write_bytes(self.bytes)
        self.save(data)
        self.assertEqual(verify.verify(assets=self.root/'assets'),data)
        item['asset']='source.zip';self.save(data)
        with self.assertRaises(ValueError):verify.verify()


if __name__=='__main__':unittest.main()
