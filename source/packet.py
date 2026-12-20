from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
from pathlib import Path
pages=[
('Letter   /   1 of 2','Please review the wage entry','To the claims examiner  /  Training file M','I’m asking you to revisit the wage line in your evaluation. Your message refers to two schedule entries but no employer confirmation. The employer’s statement is in Exhibit D, page 11. It confirms two missed shifts at $210 each.','I was stopped when the other vehicle struck mine. Exhibit A contains my account and a separate observer’s note. The two accounts agree that the car was stationary. The observer could not see the signal.','Please confirm whether you will include the $420 in your evaluation. If you still need another record, please identify it so I can address the specific gap.'),
('Letter   /   2 of 2','What the figures show','A request for clarification, not an offer to release claims','The attached provider statement lists $2,590 in charges. A separate payer statement lists $1,000 issued toward those same charges. I have requested confirmation that it posted. I am not counting the $1,000 a second time.','The employer confirms unpaid shifts on May 8 and May 9. The listed charges plus wage shortfall are $3,010 before questions of adjustments, responsibility, coverage or repayment. This calculation does not assign a value to pain or inconvenience.','Please send a revised calculation or identify each disputed line and the reason for excluding it. Thank you for reviewing the attached records.'),
('Packet map','Exhibit index','Check the final PDF against this list.','A     Incident accounts     /     pages 4–5','B     Care and recovery summary     /     pages 6–8','C     Billing and benefit statements     /     pages 9–10','D     Employer confirmation     /     page 11'),
('Exhibit A   /   1 of 2','Driver’s account','May 6   /   First-hand recollection','I had stopped behind a van near the intersection. I felt an impact from behind. I did not see the other vehicle before the impact.','I remember speaking with the other driver. I cannot reliably estimate the speed of either vehicle at the time the other driver first noticed me.','I took pictures after moving to a safe location. The photos show the damage, not the original position of the vehicles. No photos are included in this training packet.'),
('Exhibit A   /   2 of 2','Observer’s note','May 7   /   Separate account','I was walking across the parking area. I saw a small stationary car behind a van. A second car moved toward the back of the small car and I heard a noise.','A delivery truck blocked my view of the traffic signal. I could not see the second driver’s hands or the dashboard.','I did not hear the conversation after the collision.'),
('Exhibit B   /   1 of 3','First visit','May 7   /   Fictional care summary','Reported by the patient. The shoulder felt sore overnight. Lifting a bag was harder than usual. The patient described earlier soreness after long shifts.','Recorded observation. The patient stopped reaching overhead during the examination. The summary does not state that a single event explains every symptom.','Plan as recorded. Follow-up assessment arranged. The full chart is not part of this exercise.'),
('Exhibit B   /   2 of 3','Therapy entry','May 9   /   Fictional SOAP excerpt','S   /   Subjective. The patient reported difficulty lifting a full grocery bag and sleeping on one side.','O   /   Objective. The therapist recorded a limited overhead reach during the appointment.','A   /   Assessment. The note describes reduced function. It offers no opinion about legal fault or wage loss.','P   /   Plan. Reassessment scheduled for May 16.'),
('Exhibit B   /   3 of 3','Recovery notes','Claimant’s own log   /   Selected entries','May 8. A neighbor helped unload groceries. I carried light items one at a time. I missed a scheduled shift.','May 9. Missed the second shift. I attended a therapy appointment. I could still drive to the store.','May 16. I carried one bag upstairs without stopping. I still asked for help with the large box. I have not obtained the provider’s follow-up note yet.'),
('Exhibit C   /   1 of 2','Provider statement','Statement date   /   May 18','First visit, May 7     /     $890\nTherapy visit, May 9     /     $700\nFollow-up, May 16     /     $1,000','Total charges     /     $2,590','The statement lists charges before any later payments or adjustments. No final patient responsibility appears on this statement.'),
('Exhibit C   /   2 of 2','Payer statement','Payment date   /   May 21','Payee     /     Provider listed on page 9\nAmount issued     /     $1,000\nReference     /     TRAINING-PAYMENT','The payment relates to services already included in the provider’s statement.','The payer has recorded issuance. No updated provider ledger confirming posting is included. The amount ultimately owed is unresolved.'),
('Exhibit D   /   1 of 1','Employer confirmation','May 23   /   Extract for training use','The worker was scheduled on May 8 and May 9. Both shifts are recorded as missed and unpaid. No paid leave replaced the earnings.','Two shifts at $210 per shift     /     $420 total','Payroll can confirm scheduling and nonpayment. The employer offers no medical opinion on the reason for the absences.')]
ink='#192d28';red='#8c392d'
for count,filename in [(10,'Practice-export.pdf'),(11,'Practice-corrected.pdf')]:
 c=canvas.Canvas(filename,pagesize=(612,792),invariant=True)
 c.setTitle('SEKDEK Legal | Fictional packet M')
 for i,(kind,title,subtitle,*ps) in enumerate(pages[:count],1):
  def text(x,y,s,f='Helvetica',sz=12,color=ink):
   c.setFont(f,sz);c.setFillColor(HexColor(color));c.drawString(x,y,s)
   assert x+c.stringWidth(s,f,sz)<=563,s
  text(54,732,'SEKDEK   /   LEGAL','Helvetica-Bold',12)
  text(365,732,'FICTIONAL TRAINING FILE   /   M','Helvetica-Bold',10,red)
  c.setStrokeColor(HexColor(ink));c.line(54,712,558,712)
  text(54,664,kind.upper(),'Helvetica-Bold',11,red)
  text(54,605,title,'Times-Roman',34)
  text(54,568,subtitle,'Times-Italic',16)
  y=512
  for p in ps:
   for line in simpleSplit(p,'Helvetica',13,493):
    text(54,y,line,'Helvetica',13);y-=20
   y-=21
  assert y>118
  text(54,98,'Training material only. Invented facts. Do not send, sign or file.','Helvetica-Oblique',10,red)
  c.line(54,78,558,78)
  text(54,53,'EXHIBIT LAB    /    LESSON 02','Helvetica-Bold',9)
  text(500,53,'PAGE  %02d'%i,'Helvetica-Bold',10)
  c.showPage()
 c.save()
