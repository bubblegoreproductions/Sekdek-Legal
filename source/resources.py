base='https://www.courts.wa.gov/'
king='https://kingcounty.gov/en/'
state='https://app.leg.wa.gov/'
r={
'rules':('Washington court rules',base+'court_rules/'),
'help':('Washington legal help',base+'self-help/get-legal-help/'),
'kc':('KC Script Portal','https://dja-prd-ecexap1.kingcounty.gov/'),
'guide':('KC account guide','https://cdn.kingcounty.gov/-/media/king-county/depts/dja/portal-QSGs/create-account/QSG-CreateAccount_English.pdf'),
'kd':('District Court registration','https://districtcourt.kingcounty.gov/help/e-filing-resources'),
'ac':('Appellate portal','https://ac.courts.wa.gov/'),
'apg':('Individual registration','https://ac.courts.wa.gov/index.cfm?fa=reg.regInv'),
'fed':('Western District of Washington','https://www.wawd.uscourts.gov/node/73'),
'fedg':('Federal registration guide','https://www.wawd.uscourts.gov/sites/wawd/files/External_User_Registration_Manual_prose.pdf'),
'opinions':('Washington opinions',base+'opinions/'),
'taylor':('Taylor v. Shigaki • opinion','https://law.justia.com/cases/washington/court-of-appeals/1997/84-wash-app-723.html'),
'tripp':('Liberty Mutual v. Tripp • opinion','https://law.justia.com/cases/washington/supreme-court/2001/68362-0-1.html'),
'med':('Medicare recovery','https://www.cms.gov/medicare/coordination-benefits-recovery/beneficiary-services/recovery-process'),
'wac':('WAC 284-30-330',state+'wac/default.aspx?cite=284-30-330'),
'ifcag':('IFCA notice guide','https://www.insurance.wa.gov/laws-rules/insurance-fair-conduct-act-ifca'),
'service':('Serving insurers','https://www.insurance.wa.gov/laws-rules/service-legal-process-sop'),
'forms':('King County civil forms',king+'court/superior-court/courts-jails-legal-system/civil/forms'),
'lcr':('King County LCR 7',king+'dept/dja/courts-jails-legal-system/superior-court-local-rules/local-civil-rules/lcr-7'),
'kcarr':('King County LCAR 2.1','https://cdn.kingcounty.gov/en/dept/dja/courts-jails-legal-system/superior-court-local-rules/local-rules-civil-arbitration/lcar-2-1'),
'sccar':('SCCAR 7.1',base+'court_rules/pdf/SCCAR/SUP_SCCAR_07_01_00.pdf'),
'waiver':('King County fee waiver',king+'dept/dja/courts-jails-legal-system/courts-financial/fees-payments/fee-waiver'),
'lni':('Workplace retaliation','https://www.lni.wa.gov/workers-rights/workplace-complaints/discrimination-in-the-workplace/'),
'clark':('Clark County District Court • local rules',base+'court_rules/pdf/LCR/06/DIS/LCR_Clark_DIS.pdf'),
'plain':('Washington plain language','https://governor.wa.gov/plain-language'),
'pl':('Plain Writing Act § 6','https://www.govinfo.gov/content/pkg/PLAW-111publ274/pdf/PLAW-111publ274.pdf'),
'faretta':('Faretta v. California','https://supreme.justia.com/cases/federal/us/422/806/'),
'fedlaw':('28 USC § 1654','https://www.law.cornell.edu/uscode/text/28/1654'),
'art':('The Creative Legality of SEKDEK','https://www.sekdek.com/legal/')}
for k,n in dict(limit='4.16.080',start='4.16.170',lien='60.40.010',uim='48.22.030',ifca='48.30.015',arb='7.04A.060',trial='7.06.050',costs='7.06.060',fees='4.84.290',upl='2.48.180',injury='4.28.360',safety='49.17.160').items():r[k]=('RCW '+n,state+'rcw/default.aspx?cite='+n)
for t,p,ns in [('GR','GA_GR','14 14.1 24 31 34'),('CR','SUP_CR','4 5 6 8 10 11 12 26 36 41 56'),('RAP','APP_RAP','2.2 2.5 5.1 5.2 9.2 9.6 10.2 10.3 10.4 18.17 18.1 13.4')]:
 for n in ns.split():
  a,b=(n+'.0').split('.')[:2]
  k=('r' if t=='RAP' else t.lower())+n.replace('.','')
  r[k]=(t+' '+n,base+'court_rules/pdf/'+t+'/'+p+'_'+a.zfill(2)+'_'+b.zfill(2)+'_00.pdf')
r['r2']=r['r22']
r['spell']=('The Spell of Language • Brice Frillici','https://www.sekdek.com/blog/the-spell-of-language-words-as-tools-of-control-and-perception')
r['ham']=('Labeaume v. First National Insurance Co. of America, No. 60380-2-II, slip op. at 11 (PDF p. 12), discussing Hamilton.','https://www.courts.wa.gov/opinions/pdf/D2%2060380-2-II%20Published%20Opinion.pdf#page=12')
r['cr2a']=('CR 2A',base+'court_rules/pdf/CR/SUP_CR_2A_00_00.pdf')
r['lcr40']=('King County LCR 40',king+'dept/dja/courts-jails-legal-system/superior-court-local-rules/local-civil-rules/lcr-40')
r['sccar12']=('SCCAR 1.2',base+'court_rules/pdf/SCCAR/SUP_SCCAR_01_02_00.pdf')
r['substitution']=('RCW 48.22.040',state+'RCW/default.aspx?cite=48.22.040')
