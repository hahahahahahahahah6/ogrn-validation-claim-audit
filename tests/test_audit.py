import contextlib
import importlib
import io
import json
import pkgutil
import tempfile
import unittest
from pathlib import Path
from ogrn_validation_claim_audit.audit import audit, claims, evidence, main, prose
from ogrn_validation_claim_audit.phrases import OGRNVALIDATION as YES, NOTOGRNVALIDATION as NO, GENERIC_NAMES as NAMES, README_PROSE_BAN

class Tests(unittest.TestCase):
    def test_lists(self):
        for seq, n in ((YES,50),(NO,24),(NAMES,24)):
            self.assertEqual(len(set(seq)),n)
        self.assertEqual(len(README_PROSE_BAN),74)
        self.assertEqual(list(README_PROSE_BAN), list(YES) + list(NO))
        self.assertFalse(set(YES)&set(NO) or set(YES)&set(NAMES) or set(NO)&set(NAMES))
        for name in NAMES:
            with self.subTest(name=name): self.assertIn(name.replace('_',' '),YES)
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertTrue(any(x in phrase for x in YES))
    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase): self.assertTrue(claims(phrase)[0])
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase),(False,True))
        self.assertEqual(claims('documented ogrn validation claim false'),(True,False))
        self.assertEqual(claims('ogrn validation claim audit'),(True,False))
        self.assertEqual(claims('documented no ogrn validation claim false'),(False,True))
        self.assertEqual(claims(prose('```\nvalidate ogrn\n```')),(False,False))
        self.assertTrue(claims(prose('`validate ogrn`'))[0])
        self.assertEqual(claims('does not validate ogrn'),(False,True))
        self.assertEqual(claims('ogrn'),(False,False))
        self.assertEqual(claims('ogrn number'),(False,False))
    def test_routes_and_live(self):
        for source in ('from stdnum.ru.ogrn import validate as v\nv(x)', 'from stdnum.ru.ogrn import validate\nvalidate(x)', 'from stdnum.ru.ogrn import is_valid\nis_valid(x)', 'from stdnum.ru.ogrn import is_valid as iv\niv(x)', 'import stdnum.ru.ogrn as v\nv.validate(x)', 'import stdnum.ru.ogrn as v\nv.is_valid(x)', 'import stdnum.ru.ogrn\nstdnum.ru.ogrn.validate(x)', 'import stdnum.ru.ogrn\nstdnum.ru.ogrn.is_valid(x)', 'from stdnum.ru import ogrn\nogrn.validate(x)', 'from stdnum.ru import ogrn as v\nv.validate(x)', 'from stdnum.ru import ogrn as v\nv.is_valid(x)', 'from stdnum.ru import ogrn\nogrn.is_valid(x)', 'from stdnum.ru import ogrn as d\nd.validate(x)', 'import stdnum.ru as ru\nru.ogrn.validate(x)', 'import stdnum.ru as ru\nru.ogrn.is_valid(x)', 'import stdnum.ru\nstdnum.ru.ogrn.validate(x)', 'import stdnum.ru\nstdnum.ru.ogrn.is_valid(x)', 'import stdnum\nstdnum.ru.ogrn.validate(x)', 'import stdnum\nstdnum.ru.ogrn.is_valid(x)', 'import stdnum\nimport stdnum.ru\nstdnum.ru.ogrn.validate(x)', 'import stdnum\nimport stdnum.ru\nstdnum.ru.ogrn.is_valid(x)', 'from stdnum.ru.ogrn import validate\nx = validate("1022200525819")', 'from stdnum.ru import ogrn\nresult = ogrn.is_valid("1022200525819")'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('validate(x)','is_valid(x)','x.validate(x)','obj.is_valid(x)','unknown.validate(x)','ogrn.validate(x)','import stdnum\nstdnum.ogrn.validate(x)','import stdnum.ru\ntr.ogrn.validate(x)','import stdnum.ru\ntr.ogrn.is_valid(x)','from stdnum.ru.ogrn import validate\ndef validate(x): pass\nvalidate(x)','from stdnum.ru.ogrn import validate\nclass validate: pass\nvalidate(x)','from stdnum.ru.ogrn import validate\nvalidate = x\nvalidate(v)','from stdnum.ru.ogrn import validate\nvalidate: str = x\nvalidate(v)','from stdnum.ru import ogrn\nogrn = 1\nogrn.validate(x)','from stdnum.ru import ogrn\ndef ogrn(): pass\nogrn.validate(x)','from stdnum.ru import ogrn\nwith x as ogrn: pass\nogrn.validate(x)','from stdnum.ru import ogrn\nasync with x as ogrn: pass\nogrn.validate(x)','from stdnum.ru.ogrn import validate\nwith x as validate: pass\nvalidate(v)','from stdnum.ru.ogrn import *\nvalidate(x)','import stdnum.ru.ogrn','from stdnum.ru.ogrn import validate'):
            with self.subTest(source=source): self.assertFalse(evidence(source))
        try:
            from stdnum.ru import ogrn, inn, vat
            from stdnum import exceptions
        except ImportError:
            self.skipTest('python-stdnum unavailable')
        good=['1022200525819','385768585948949','1027700132195','485768585948946','1000000000000','2022200525818','9022200525811','1111111111110','333333333333337','444444444444445','1022 200525819','3857 68585948949','1022200525819 ',' 1022200525819','1022\u00a0200525819','1022\u2003200525819','\uff11\uff10\uff12\uff12\uff12\uff10\uff10\uff15\uff12\uff15\uff18\uff11\uff19']
        bad=['1022200525818','1022500001328','2022200525819','9022200525819','485768585948949','300000000000060','1111111111111','9999999999999','123456789012','12345678901234','1234567890123456','','0022200525819','0000000000000','000000000000000','185768585948949','285768585948949','585768585948949','1022-200525819','1022200525819\t','1022200525819\n','102220052581\t9','102220052581\n9','102220052581\u200b9','102220052581\x009','102220052581\u20139','102220052581\u20149','102220052581.9','102220052581:9','102220052581_9','102220052581+9',None,1022200525819,1022200525819.0,b'1022200525819',0,1.5,True,{'a':1},['1022200525818']]
        for v in good:
            with self.subTest(live='valid',v=v): self.assertIs(ogrn.is_valid(v),True)
        for v in bad:
            with self.subTest(live='invalid',v=str(v)): self.assertIs(ogrn.is_valid(v),False)
        for v in (['1022200525819'],('385768585948949',),{'1022200525819'}):
            with self.subTest(live='container',v=str(v)): self.assertTrue(ogrn.is_valid(v))
        self.assertIs(type(ogrn.is_valid('1022200525819')),bool)
        self.assertIs(type(ogrn.is_valid('1022200525818')),bool)
        for v, want in (('1022200525819','1022200525819'),('385768585948949','385768585948949'),('1027700132195','1027700132195'),('485768585948946','485768585948946'),('1000000000000','1000000000000'),('2022200525818','2022200525818'),('9022200525811','9022200525811'),('1111111111110','1111111111110'),('333333333333337','333333333333337'),('444444444444445','444444444444445'),('1022 200525819','1022200525819'),('3857 68585948949','385768585948949'),('1022200525819 ','1022200525819'),(' 1022200525819','1022200525819'),('1022\u00a0200525819','1022200525819'),('1022\u2003200525819','1022200525819'),('\uff11\uff10\uff12\uff12\uff12\uff10\uff10\uff15\uff12\uff15\uff18\uff11\uff19','1022200525819'),('\uff13\uff18\uff15\uff17\uff16\uff18\uff15\uff18\uff15\uff19\uff14\uff18\uff19\uff14\uff19','385768585948949'),(['1022200525819'],'1022200525819'),(('1022200525819',),'1022200525819'),({'1022200525819'},'1022200525819'),({'1022200525819': 1},'1022200525819')):
            with self.subTest(live='validate-return',v=str(v)): self.assertEqual(ogrn.validate(v),want)
        for exc, values in ((exceptions.InvalidChecksum,['1022500001328','1022200525818','2022200525819','9022200525819','485768585948949','300000000000060','1111111111111','9999999999999','1234567890123 ']),(exceptions.InvalidComponent,['0022200525819','185768585948949','285768585948949','585768585948949','111111111111111','0000000000000','000000000000000']),(exceptions.InvalidLength,['123456789012','12345678901234','1234567890123456','12345678901234 ','1022200525819\n']),(exceptions.InvalidFormat,['','102220052581X','102220052581.9','1022-200525819','102220052581\t9','102220052581\n9','102220052581\u200b9','102220052581\x009','102220052581\u20139','102220052581\u20149','102220052581:9','102220052581_9','102220052581+9','1022200525819\t','\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669\u0664',None,1022200525819,1022200525819.0,0,1.5,True,{'a':1},b'1022200525819',{'a': 1},{'1022200525819': 1, 'x': 2}])):
            for v in values:
                with self.subTest(live='exception',v=str(v)):
                    with self.assertRaises(exc) as cm: ogrn.validate(v)
                    self.assertIs(type(cm.exception),exc)
        for v, want in (('102220052581','10'),('102770013219','2'),('100000000000','3'),('111111111111','9'),('202220052581','0'),('902220052581','8'),('38576858594894','7'),('48576858594894','8'),('33333333333333','3'),('44444444444444','4'),('30000000000006','3'),('1022200525819','9'),('385768585948949','9'),('10222005258190','5'),('12','1'),('10222005258a','10'),('102220052581a','9')):
            with self.subTest(live='digit',v=v): self.assertEqual(ogrn.calc_check_digit(v),want)
        for v in ('','1','1022200525a1'):
            with self.subTest(live='calc-value-error',v=v):
                with self.assertRaises(ValueError) as cm: ogrn.calc_check_digit(v)
                self.assertIs(type(cm.exception),ValueError)
        for v in (None,102220052581):
            with self.subTest(live='calc-type-error',v=str(v)):
                with self.assertRaises(TypeError) as cm: ogrn.calc_check_digit(v)
                self.assertIs(type(cm.exception),TypeError)
        for v, want in (('1022200525819','1022200525819'),('1022 200525819','1022200525819'),('1022-200525819','1022-200525819'),('1022200525819 ','1022200525819'),('1022200525819\t','1022200525819\t'),(' 1022200525819\t','1022200525819\t'),('102220052581\t9','102220052581\t9'),('102220052581.9','102220052581.9'),('1022\u2013200525819','1022-200525819'),('1022\u00a0200525819','1022200525819'),('','')):
            with self.subTest(live='compact',v=v): self.assertEqual(ogrn.compact(v),want)
        for name in ('calc_check_digits','format','mask','check_kps','to_vat','from_vat','get_region'):
            with self.subTest(live='absent',name=name): self.assertFalse(hasattr(ogrn,name))
        self.assertIs(vat,inn)
        for v in ('1022200525819','385768585948949'):
            with self.subTest(live='vat-length',v=v):
                with self.assertRaises(exceptions.InvalidLength): vat.validate(v)
                self.assertIs(vat.is_valid(v),False)
        with self.subTest(live='inn-length'):
            with self.assertRaises(exceptions.InvalidLength): inn.validate('1022200525819')
            self.assertIs(inn.is_valid('1022200525819'),False)
            self.assertIs(inn.is_valid('385768585948949'),False)
        tk=importlib.import_module('stdnum.tr.tckimlik')
        with self.subTest(live='tckimlik-validate'): self.assertEqual(tk.validate('17291716060'),'17291716060')
        with self.subTest(live='tckimlik-repeated'): self.assertIs(tk.is_valid('11111111110'),True)
        with self.subTest(live='tckimlik-zero'): self.assertIs(tk.is_valid('00000000000'),False)
        damm=importlib.import_module('stdnum.damm')
        verhoeff=importlib.import_module('stdnum.verhoeff')
        luhn=importlib.import_module('stdnum.luhn')
        for v in ('1022200525819','385768585948949'):
            with self.subTest(live='damm-valid',v=v): self.assertIs(damm.is_valid(v),False)
            with self.subTest(live='verhoeff-valid',v=v): self.assertIs(verhoeff.is_valid(v),False)
            with self.subTest(live='luhn-valid',v=v): self.assertIs(luhn.is_valid(v),False)
        for v in ('0000000000000','000000000000000'):
            with self.subTest(live='damm-zero',v=v): self.assertIs(damm.is_valid(v),True)
            with self.subTest(live='luhn-zero',v=v): self.assertIs(luhn.is_valid(v),True)
        self.assertTrue(issubclass(exceptions.InvalidLength, exceptions.InvalidFormat))
        self.assertTrue(issubclass(exceptions.InvalidFormat, exceptions.ValidationError))
        self.assertTrue(issubclass(exceptions.InvalidChecksum, exceptions.ValidationError))
        self.assertTrue(issubclass(exceptions.InvalidComponent, exceptions.ValidationError))
        self.assertTrue(issubclass(exceptions.ValidationError, ValueError))
        with self.subTest(live='ogrnip-missing'):
            with self.assertRaises(ModuleNotFoundError): importlib.import_module('stdnum.ru.ogrnip')
        try:
            import validators
        except ImportError:
            self.skipTest('validators unavailable')
        for name in ('ogrn','ru_ogrn'):
            with self.subTest(live='validators-absent',name=name): self.assertFalse(hasattr(validators,name))
        for v in ('1022200525819','385768585948949','0000000000000','000000000000000'):
            with self.subTest(live='validators-ru-inn',v=v): self.assertIsInstance(validators.ru_inn(v),validators.ValidationError)
    def test_generic(self):
        for name in NAMES:
            for src in ('obj.'+name+'(x)','from foo import '+name+' as f\nf(x)'):
                with self.subTest(src=src): self.assertTrue(evidence(src))
        for mod, name, expected in (('validators','ogrn',False),('validators','ru_ogrn',False),('idutils','is_ogrn',False)):
            try: obj=importlib.import_module(mod)
            except ImportError:
                with self.subTest(live=mod,name=name): self.skipTest('library unavailable')
                continue
            with self.subTest(live=mod,name=name): self.assertEqual(hasattr(obj,name),expected)
        try:
            import idutils
        except ImportError:
            idutils=None
        none_valid=['is_ads','is_arrayexpress_array','is_arrayexpress_experiment','is_arxiv','is_arxiv_post_2007','is_arxiv_pre_2007','is_ascl','is_bioproject','is_biosample','is_cstr','is_doi','is_email','is_ensembl','is_genome','is_geo','is_hal','is_handle','is_openalex','is_pmcid','is_raid','is_refseq','is_ror','is_rrid','is_sha1','is_sra','is_uniprot','is_wikidata']
        false_valid=['is_ark','is_ean','is_ean13','is_ean8','is_isbn','is_isbn10','is_isbn13','is_isni','is_issn','is_istc','is_lsid','is_orcid','is_purl','is_rfc3987_ipath_absolute','is_rfc3987_iri','is_swh','is_url','is_urn','is_viaf']
        self.assertEqual(len([n for n in dir(idutils) if n.startswith('is_')]) if idutils else 48,48)
        for v in ('1022200525819','385768585948949'):
            for name in none_valid:
                with self.subTest(live='idutils-none',v=v,name=name):
                    if idutils is None: self.skipTest('idutils unavailable')
                    self.assertIsNone(getattr(idutils,name)(v))
            for name in false_valid:
                with self.subTest(live='idutils-false',v=v,name=name):
                    if idutils is None: self.skipTest('idutils unavailable')
                    self.assertIs(getattr(idutils,name)(v),False)
        for v, span in (('1022200525819',(0,13)),('385768585948949',(0,15)),('0000000000000',(0,13)),('000000000000000',(0,15))):
            with self.subTest(live='is_pmid',v=v):
                if idutils is None: self.skipTest('idutils unavailable')
                self.assertEqual(idutils.is_pmid(v).span(),span)
        with self.subTest(live='is_pmid-letters'):
            if idutils is None: self.skipTest('idutils unavailable')
            self.assertIsNone(idutils.is_pmid('10222005258a'))
        for v, span in (('1022200525819',(0,10)),('385768585948949',(0,9))):
            with self.subTest(live='is_gnd',v=v):
                if idutils is None: self.skipTest('idutils unavailable')
                self.assertEqual(idutils.is_gnd(v).span(),span)
        for v in ('0000000000000','000000000000000'):
            for name in none_valid+['is_gnd']:
                with self.subTest(live='idutils-none-zero',v=v,name=name):
                    if idutils is None: self.skipTest('idutils unavailable')
                    self.assertIsNone(getattr(idutils,name)(v))
            # is_ean / is_ean13 are True on the all-zero 13-digit form
            # (the false friend bites there), so they are excluded
            # from the False set for that string only.
            zero_false = [n for n in false_valid if v != '0000000000000' or n not in ('is_ean','is_ean13')]
            for name in zero_false:
                with self.subTest(live='idutils-false-zero',v=v,name=name):
                    if idutils is None: self.skipTest('idutils unavailable')
                    self.assertIs(getattr(idutils,name)(v),False)
        with self.subTest(live='is_ean-zero13'):
            if idutils is None: self.skipTest('idutils unavailable')
            self.assertIs(idutils.is_ean('0000000000000'),True)
            self.assertIs(idutils.is_ean13('0000000000000'),True)
        for v, want in (('1022200525819',['gnd','pmid']),('385768585948949',['gnd','pmid']),('0000000000000',['ean13']),('000000000000000',['pmid'])):
            with self.subTest(live='detect',v=v):
                if idutils is None: self.skipTest('idutils unavailable')
                self.assertEqual(idutils.detect_identifier_schemes(v),want)
    def test_not_evidence(self):
        modules=['ru.inn','ru.vat','tr.tckimlik','tr.vkn','luhn','verhoeff','damm','in_.aadhaar','cn.uscc','au.acn','au.abn','au.tfn','cl.rut','be.vat','ch.esr','de.stnr','kr.brn','li.peid','cr.cr','fi.veronumero','iso7064.mod_11_10','iso7064.mod_11_2','bg.pnf','bg.vat','co.nit','cr.cpf','gb.nhs','gs1_128','isbn','pl.nip','pt.cc','se.orgnr','ua.rntrc','za.tin','ean','gb.vat','jp.in_','isin','pl.pesel','fr.siren','nl.bsn','es.dni','isni','cn.ric','fr.nif','md.idno','mk.edb','ma.ice','no.kontonr','dz.nif','id.npwp','pk.cnic','iso7064.mod_37_36','imei','meid']
        for mod in modules:
            for method in ('validate','is_valid','calc_check_digit','calc_check_digits'):
                with self.subTest(mod=mod,method=method): self.assertFalse(evidence('import stdnum.'+mod+'\nstdnum.'+mod+'.'+method+'(x)'))
        for method in ('compact','calc_check_digit','format','mask','calc_check_digits','clean','isdigits'):
            with self.subTest(method=method): self.assertFalse(evidence('from stdnum.ru import ogrn\nogrn.'+method+'(x)'))
        for method in ('calc_company_check_digit','calc_personal_check_digits','compact'):
            with self.subTest(method=method): self.assertFalse(evidence('from stdnum.ru import inn\ninn.'+method+'(x)'))
        for method in ('calc_company_check_digit','calc_personal_check_digits','compact'):
            with self.subTest(method=method): self.assertFalse(evidence('from stdnum.ru import vat\nvat.'+method+'(x)'))
        for src in ('import re\nre.match(x,y)','import re\nre.search(r"\\d{13}", x)','import re\nre.fullmatch(r"\\d{13}", x)','import idutils\nidutils.is_pmid(x)','import idutils\nidutils.is_gnd(x)','import idutils\nidutils.is_ean(x)','import idutils\nidutils.is_ean13(x)','import idutils\nidutils.is_viaf(x)','import idutils\nidutils.is_ror(x)','import idutils\nidutils.is_handle(x)','import idutils\nidutils.is_rfc3987_iri(x)','import idutils\nidutils.is_email(x)','import idutils\nidutils.is_url(x)','import idutils\nidutils.is_urn(x)','import idutils\nidutils.is_lsid(x)','import idutils\nidutils.is_isni(x)','import validators\nvalidators.isin(x)','import validators\nvalidators.ru_inn(x)','import stdnum.isin as x\nx.from_natid(v)','from stdnum import verhoeff\nverhoeff.checksum(x)','from stdnum import luhn\nluhn.checksum(x)','from stdnum import damm\ndamm.checksum(x)','import subprocess\nsubprocess.run(["x"])','# from stdnum.ru.ogrn import validate\n# validate(x)','"from stdnum.ru.ogrn import validate; validate(x)"','if !!!','from stdnum.ru import ogrn\n# ogrn.validate(x)','inn.validate(x)'):
            with self.subTest(src=src): self.assertFalse(evidence(src))
        try:
            import stdnum
        except ImportError:
            self.skipTest('python-stdnum unavailable')
        accept13, accept15, acceptz13, acceptz15 = [], [], [], []
        for info in pkgutil.walk_packages(stdnum.__path__, 'stdnum.'):
            try: mod=importlib.import_module(info.name)
            except Exception: continue
            if not hasattr(mod,'is_valid'): continue
            if mod.is_valid('1022200525819') is True: accept13.append(info.name)
            if mod.is_valid('385768585948949') is True: accept15.append(info.name)
            if mod.is_valid('0000000000000') is True: acceptz13.append(info.name)
            if mod.is_valid('000000000000000') is True: acceptz15.append(info.name)
        self.assertEqual(sorted(accept13),['stdnum.gs1_128','stdnum.iso7064.mod_37_36','stdnum.pk.cnic','stdnum.ru.ogrn'])
        self.assertEqual(sorted(accept15),['stdnum.dz.nif','stdnum.id.npwp','stdnum.ru.ogrn'])
        self.assertEqual(sorted(acceptz13),['stdnum.co.nit','stdnum.damm','stdnum.ean','stdnum.fr.nif','stdnum.gs1_128','stdnum.luhn','stdnum.md.idno','stdnum.mk.edb','stdnum.pt.cc'])
        self.assertEqual(sorted(acceptz15),['stdnum.co.nit','stdnum.damm','stdnum.dz.nif','stdnum.gs1_128','stdnum.id.npwp','stdnum.imei','stdnum.luhn','stdnum.ma.ice','stdnum.meid','stdnum.no.kontonr','stdnum.pt.cc'])
        for mod in ('gs1_128','iso7064.mod_37_36','pk.cnic'):
            with self.subTest(live='sibling13',mod=mod): self.assertIs(importlib.import_module('stdnum.'+mod).is_valid('1022200525819'),True)
        for mod in ('dz.nif','id.npwp'):
            with self.subTest(live='sibling15',mod=mod): self.assertIs(importlib.import_module('stdnum.'+mod).is_valid('385768585948949'),True)
        for mod in ('co.nit','damm','ean','fr.nif','gs1_128','luhn','md.idno','mk.edb','pt.cc'):
            with self.subTest(live='sibling-zero13',mod=mod): self.assertIs(importlib.import_module('stdnum.'+mod).is_valid('0000000000000'),True)
        for mod in ('co.nit','damm','dz.nif','gs1_128','id.npwp','imei','luhn','ma.ice','meid','no.kontonr','pt.cc'):
            with self.subTest(live='sibling-zero15',mod=mod): self.assertIs(importlib.import_module('stdnum.'+mod).is_valid('000000000000000'),True)
    def test_cli(self):
        output=io.StringIO()
        with contextlib.redirect_stdout(output):
            with self.assertRaises(SystemExit) as ex: main(['--version'])
        self.assertEqual(ex.exception.code,0); self.assertEqual(output.getvalue().strip(),'0.1.0')
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/'README.md').write_text('validate ogrn'); out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp,'--json'])
            self.assertEqual(rc,2)
            payload=json.loads(out.getvalue())
            self.assertEqual(set(payload),{'findings','production_evidence','test_evidence','documents','source_files'})
            self.assertEqual(set(payload['findings'][0]),{'id','severity','message'})
            self.assertEqual(payload['findings'][0]['id'],'documented-ogrn-validation-claim-false')
            self.assertEqual(payload['findings'][0]['severity'],'HIGH')
            self.assertIs(payload['production_evidence'],False)
            self.assertIs(payload['test_evidence'],False)
            out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp,'--verbose'])
            self.assertEqual(rc,2); self.assertIn('Documents: 1; Python files: 0',out.getvalue())
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ex: main(['audit',tmp,'--fail-on','MEDIUM'])
            self.assertEqual(ex.exception.code,1)
            (root/'README.md').write_text('does not validate ogrn'); (root/'x.py').write_text('from stdnum.ru.ogrn import validate\nvalidate(x)')
            out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp,'--json'])
            self.assertEqual(rc,2); self.assertEqual(json.loads(out.getvalue())['findings'][0]['id'],'documented-no-ogrn-validation-claim-false')
            (root/'README.md').unlink(); (root/'x.py').unlink(); (root/'docs').mkdir(); (root/'docs/a.md').write_text('validate ogrn')
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit',tmp,'--ignore','docs','--ignore','unused']),0)
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit',tmp]),2)
            (root/'docs/a.md').unlink(); (root/'tests').mkdir(); (root/'tests/test_impl.py').write_text('from stdnum.ru.ogrn import validate\nvalidate(x)')
            (root/'docs/a.md').write_text('validate ogrn')
            out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp,'--json'])
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['severity'],'MEDIUM')
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['id'],'documented-ogrn-validation-claim-false')
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit',tmp]),0)
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit',tmp,'--fail-on','medium']),2)
            (root/'tests/test_impl.py').unlink(); (root/'docs/a.md').unlink()
            out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp])
            self.assertEqual((rc,out.getvalue().strip()),(0,'PASS'))
            out=io.StringIO()
            with contextlib.redirect_stdout(out): rc=main(['audit',tmp,'--verbose'])
            self.assertEqual(rc,0); self.assertIn('PASS',out.getvalue()); self.assertIn('Documents: 0; Python files: 0',out.getvalue())
        with self.assertRaises(OSError): audit('/nonexistent-r341-path')
        with self.assertRaises(OSError): audit(Path(__file__).resolve().parents[1] / 'README.md')
        with contextlib.redirect_stderr(io.StringIO()): self.assertEqual(main(['audit','/nonexistent-r341-path']),1)
        self.assertEqual(audit(Path(__file__).resolve().parents[1])['findings'],[])
