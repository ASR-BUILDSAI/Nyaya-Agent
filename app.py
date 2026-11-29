import streamlit as st
import requests
import time
import base64
import re
import random
import urllib.parse
from datetime import datetime, timedelta
from pypdf import PdfReader
from concurrent.futures import ThreadPoolExecutor, as_completed

# 1. PAGE CONFIGURATION
st.set_page_config(page_title="Nyaya-Agent | Chambers OS", page_icon="⚖️", layout="wide")

# 2. VERBATIM SENIOR-ADVOCATE DRAFTING BLUEPRINTS (11 MULTI-PRACTICE INSTRUMENTS)
DRAFT_BLUEPRINTS = {
    "Statutory Demand Notice (Sec 138 NI Act)": """
DRAFTING BLUEPRINT — STATUTORY DEMAND NOTICE UNDER SECTION 138 READ WITH SECTION 141 NI ACT, 1881:
STRICT RULES FOR THIS TEMPLATE:
- Output ONLY the formal Legal Notice below. Do NOT output any internal notes or curly-brace instructions `{{...}}`.
- Replace every `{{...}}` instruction with the exact facts from the case record. Use uppercase bracketed placeholders `[INSERT ...]` ONLY when a specific fact (like a bank branch, reference number, or postal date) is genuinely absent from the record.
- Do NOT array any non-signatory family member or independent non-executive director who is legally immune under Section 141 NI Act / SMS Pharmaceuticals Ltd. v. Neeta Bhalla.

BY REGISTERED POST A.D. / SPEED POST / EMAIL

[NAME OF ADVOCATE]
Advocate | Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]

Ref. No.: [INSERT REF. NO.]
Date: [INSERT DATE OF DISPATCH]

To,
1. {{Populate Full Name & Address of Drawer Company / Firm / Individual from record}} ("Noticee No. 1")
2. {{Populate Full Name & Address of Authorized Signatory / Active Director u/s 141 NI Act if applicable, or omit if individual drawer}}

SUBJECT: STATUTORY DEMAND NOTICE UNDER SECTION 138 READ WITH SECTION 141 OF THE NEGOTIABLE INSTRUMENTS ACT, 1881 FOR DISHONOUR OF CHEQUE NO. {{Populate Cheque No.}} DATED {{Populate Draw Date}} FOR RS. {{Populate Exact Cheque Amount}}/-.

Sir/Madam,

Under instructions from and on behalf of my Client, {{Populate Full Name, Constitution & Address of Payee / Complainant from record}} (hereinafter referred to as "my Client"), I hereby serve upon you the following Statutory Legal Demand Notice under Section 138 read with Section 141 of the Negotiable Instruments Act, 1881:

1. **COMMERCIAL TRANSACTION & LEGALLY ENFORCEABLE DEBT:** That my Client is engaged in the business of {{populate business/supply description from record}} and supplied goods/services to Noticee No. 1 against Invoice / Contract No. {{populate invoice/contract ref and date from record}}, thereby giving rise to a liquidated and legally enforceable debt and liability of Rs. {{Populate Exact Principal Cheque Amount}}/- (Rupees {{Populate Amount in Words}} Only).
2. **VICARIOUS LIABILITY UNDER SECTION 141 NI ACT:** That Noticee No. 1 is the drawer entity and Noticee No. 2 is the Authorized Signatory of the dishonoured instrument in question and was, at the time the offence was committed, in charge of and directly responsible to Noticee No. 1 for the conduct of its day-to-day business and affairs within the meaning of Section 141 of the Negotiable Instruments Act, 1881.
3. **ISSUANCE OF NEGOTIABLE INSTRUMENT:** That in discharge of the aforesaid legally enforceable debt and liability, you issued Cheque No. {{Populate Cheque No.}} dated {{Populate Draw Date}} for an assured sum of Rs. {{Populate Exact Cheque Amount}}/- (Rupees {{Populate Amount in Words}} Only) drawn on {{Populate Drawee Bank & Branch from record, or write `[INSERT DRAWEE BANK & BRANCH]`}} in favour of my Client.
4. **PRESENTATION & DISHONOUR OF INSTRUMENT:** That my Client presented the aforesaid cheque for encashment through its collecting banker, {{Populate Collecting Bank & Branch from record, or write `[INSERT COLLECTING BANK & BRANCH]`}}; however, the said cheque was returned unpaid and dishonoured by your banker with the endorsement "{{Populate Dishonour Reason, e.g., Funds Insufficient}}" vide Bank Return Memo dated {{Populate Return Memo Date}}, intimation whereof was received by my Client on {{Populate Return Memo Receipt Date, or write `[INSERT RETURN MEMO RECEIPT DATE]`}}.
5. **STATUTORY PRESUMPTION UNDER SECTIONS 118 & 139 NI ACT:** That the dishonour of the aforesaid cheque establishes your failure to honour a valid negotiable instrument issued towards a legally enforceable debt. Under Sections 118(a) and 139 of the Negotiable Instruments Act, 1881, there is a statutory presumption that the said cheque was drawn for consideration and in discharge of a legally enforceable debt or liability.
6. **STATUTORY DEMAND UNDER SECTION 138 PROVISO (b) & (c) (SEVERED DEMAND PER SUMAN SETHI V. AJAY K. CHURIWAL):** I, therefore, under instructions from my Client, hereby call upon you to pay the exact dishonoured cheque amount of **Rs. {{Populate Exact Cheque Amount}}/- (Rupees {{Populate Amount in Words}} Only)** to my Client within a clear period of **15 (FIFTEEN) DAYS** from the date of receipt of this Legal Notice. Separately and severably from the above statutory demand of the principal cheque amount, you are also called upon to pay a sum of Rs. 15,000/- towards the professional charges of this Legal Notice.
7. **CONSEQUENCES OF DEFAULT:** Take explicit notice that in the event you fail to pay the aforesaid principal cheque amount of Rs. {{Populate Exact Cheque Amount}}/- within 15 (fifteen) clear days from the date of receipt of this Notice, my Client shall be constrained to institute criminal prosecution against you under Section 138 read with Sections 141 and 142 of the Negotiable Instruments Act, 1881 and Section 223 of the Bharatiya Nagarik Suraksha Sanhita, 2023 before the competent Court of the Learned Judicial Magistrate First Class (wherein you shall be liable for imprisonment for a term which may extend to two years, or with fine which may extend to twice the amount of the cheque, or with both), besides instituting summary civil recovery proceedings under Order XXXVII of the Code of Civil Procedure, 1908 along with statutory interest @ 18% per annum under Section 80 of the Negotiable Instruments Act, 1881, entirely at your risk, cost, and consequences.

A copy of this Statutory Legal Notice is retained in my office for record and further legal proceedings.

Yours faithfully,

[NAME OF ADVOCATE]
Advocate — Counsel for the Notice-Sender
Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]
""",

    "Reply to Legal Demand Notice (Defense)": """
DRAFTING BLUEPRINT — REPLY TO LEGAL DEMAND NOTICE (DEFENSE):
STRICT DEFENSE PLEADING RULES:
1. Output ONLY the formal Legal Reply below. Never output any `{{...}}` instructions.
2. NEVER refer to your own Clients as "Accused No. 1" or "Accused No. 2" (no court has taken cognizance yet). Always refer to them as **"Noticee No. 1"** and **"Noticee No. 2"** or **"my Clients"**.
3. NEVER invent an unverified factual defense in Part II—always keep the bold bracketed placeholders `[INSERT CLIENT'S SPECIFIC FACTUAL DEFENSE REGARDING THE UNDERLYING TRANSACTION]` and `[INSERT CLIENT'S FACTUAL DEFENSE REGARDING CUSTODY / ISSUANCE OF THE CHEQUE]` intact so the lawyer fills in the client's verified instructions.
4. Under PART II, reply sequentially to every paragraph of the Notice under reply.

WITHOUT PREJUDICE
BY REGISTERED POST A.D. / SPEED POST / EMAIL

[NAME OF ADVOCATE]
Advocate | Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]

Ref. No.: [INSERT REF. NO.]
Date: [INSERT DATE OF REPLY]

To,
{{Populate Name & Chamber Address of Complainant's Advocate from the Notice, or write `Counsel for [Complainant Name], [INSERT ADDRESS OF COMPLAINANT'S ADVOCATE]`}}

SUBJECT: REPLY ON BEHALF OF MY CLIENTS, {{Populate Name(s) of Noticee(s)}}, TO YOUR DEFECTIVE AND LEGALLY UNSUSTAINABLE DEMAND NOTICE DATED {{Populate Notice Date}} ISSUED ON BEHALF OF {{Populate Complainant Name}}.

Sir/Madam,

Under instructions from and on behalf of my Clients, {{Populate Full Name(s) & Address(es) of Noticee(s) from record}}, I hereby serve upon you the following formal Reply to your Legal Demand Notice dated {{Populate Notice Date}}:

PRELIMINARY STATEMENT OF OMNIBUS DENIAL:
At the very outset, my Clients deny each and every allegation, averment, contention, and pecuniary demand contained in your Legal Notice under reply in toto as false, frivolous, vexatious, and unsustainable in law and on facts. Save and except what is expressly admitted hereinbelow strictly as a matter of record, nothing stated in your Notice under reply shall be deemed admitted merely for want of specific traversal.

PART I — PRELIMINARY LEGAL & STATUTORY OBJECTIONS:
Without prejudice to the merits of the dispute, your Legal Notice dated {{Populate Notice Date}} is *void ab initio*, *non-est* in the eyes of law, and incapable of giving rise to any valid cause of action under Section 138 read with Section 142 of the Negotiable Instruments Act, 1881 on the following fatal statutory grounds:

1. **BAR OF LIMITATION / STALE INSTRUMENT UNDER SECTION 138 PROVISO (a) NI ACT:** {{Set out the exact cheque draw date, the 3-calendar-month expiry date under Section 138 Proviso (a) of the NI Act read with Shri Ishar Alloy Steels Ltd. v. Jayaswal Neco Ltd., (2001) 3 SCC 609, and how presentation after expiry renders the instrument stale and the notice void ab initio}}.
2. **ILLEGAL & INDIVISIBLE OMNIBUS DEMAND UNDER SECTION 138 PROVISO (b) NI ACT:** {{Set out how the notice demands an indivisible consolidated sum merging unquantified damages or penalties with the principal cheque amount without statutory severance, violating Suman Sethi v. Ajay K. Churiwal, (2000) 2 SCC 380 and Rahul Builders v. Arihant Fertilizers & Chemical, (2008) 2 SCC 321}}.
3. **ILLEGAL TRUNCATION OF MANDATORY 15-DAY CURE WINDOW UNDER SECTION 138 PROVISO (c) R/W SECTION 142(1)(b) NI ACT:** {{Set out how the notice truncates the mandatory 15 clear days from receipt prescribed under Section 138 Proviso (c), preventing any lawful cause of action from accruing under Section 142(1)(b) of the NI Act per Yogendra Pratap Singh v. Savitri Pandey, (2014) 10 SCC 713}}.
4. **IMPERMISSIBLE IMPLEADMENT OF NON-SIGNATORY / NON-EXECUTIVE DIRECTOR UNDER SECTION 141 NI ACT:** {{Set out how arraying a non-signatory, non-executive director who does not participate in day-to-day business operations is barred under Section 141 of the NI Act per SMS Pharmaceuticals Ltd. v. Neeta Bhalla, (2005) 8 SCC 89, Pooja Ravinder Devidasani v. State of Maharashtra, (2014) 16 SCC 1, and Aparna A. Shah v. Sheth Developers Pvt. Ltd., (2013) 8 SCC 71}}.

PART II — PARA-WISE REPLY ON MERITS:
Without prejudice to the preliminary statutory objections set out in Part I above, which strike at the very root of maintainability, the para-wise reply to your Notice is as under:

1. **Reply to Para 1:** That the contents of Para 1 of your Notice under reply are denied as false and incorrect. It is specifically denied that the alleged sum is due or payable by my Clients to your Client towards any legally enforceable debt or liability. [INSERT CLIENT'S SPECIFIC FACTUAL DEFENSE REGARDING THE UNDERLYING TRANSACTION].
2. **Reply to Para 2:** That the contents of Para 2 of your Notice are admitted strictly to the extent of any admission on record regarding the non-executive status of Noticee No. 2, while all allegations attempting to fasten vicarious liability under Section 141 of the NI Act are denied as wholly illegal (*SMS Pharmaceuticals Ltd. v. Neeta Bhalla*).
3. **Reply to Para 3:** That the contents of Para 3 of your Notice are denied to the extent they allege that the subject cheque was issued towards discharge of a subsisting legally enforceable liability ([INSERT CLIENT'S FACTUAL DEFENSE REGARDING CUSTODY / ISSUANCE OF THE CHEQUE]). Without prejudice, the presentation of the cheque beyond its 3-month statutory validity renders the instrument stale under Section 138 Proviso (a) of the NI Act.
4. **Reply to Para 4:** That the contents of Para 4 of your Notice regarding the bank return memo are a matter of bank record; however, it is denied that the return of a stale instrument or defective demand gives rise to any penal offence under Section 138 of the NI Act.
5. **Reply to Para 5:** That the contents of Para 5 of your Notice are vehemently denied in toto. The allegations of mala fide intent, dishonesty, or inducement are false and baseless, and no statutory presumption under Section 139 of the NI Act can be invoked in respect of a statutorily defective notice.
6. **Reply to Para 6:** That the contents of Para 6 of your Notice are denied as illegal and unsustainable in law. Your consolidated, indivisible omnibus demand exceeding the principal cheque amount without severance invalidates the demand notice under Section 138 Proviso (b) of the NI Act (*Suman Sethi v. Ajay K. Churiwal*).
7. **Reply to Para 7:** That the contents of Para 7 of your Notice are denied in toto. Any demand calling upon my Clients to make payment within a truncated period of less than 15 clear days under threat of criminal prosecution directly violates Section 138 Proviso (c) read with Section 142(1)(b) of the NI Act (*Yogendra Pratap Singh v. Savitri Pandey*).

PART III — CONCLUDING DEMAND & NOTICE OF COSTS:
In view of the fatal statutory infirmities placed on record hereinabove, your Legal Notice is *void ab initio*, *non-est* in the eyes of law, and legally unenforceable. You are hereby called upon to advise your Client to withdraw the said defective Notice forthwith in writing within 7 (seven) days of receipt of this Reply. Take explicit notice that if your Client institutes any false, malicious, or premature criminal complaint on the basis of this void Notice, this Reply shall be placed before the Learned Judicial Magistrate First Class at the pre-cognizance stage under the First Proviso to Section 223(1) of the Bharatiya Nagarik Suraksha Sanhita, 2023, and my Clients shall immediately move the Hon'ble High Court under Section 528 of the BNSS, 2023 for quashing of proceedings, besides initiating proceedings for malicious prosecution under Section 248 of the Bharatiya Nyaya Sanhita, 2023 and seeking exemplary costs, entirely at your Client's risk, cost, and peril.

A copy of this Reply is retained in my office for record and production before the competent Court of Law.

Yours faithfully,

[NAME OF ADVOCATE]
Advocate — Counsel for the Noticees
Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]
""",

    "Complaint u/s 138 NI Act r/w Sec 223 BNSS": """
DRAFTING BLUEPRINT — CRIMINAL COMPLAINT UNDER SECTION 138 R/W SECTIONS 141 & 142 NI ACT AND SECTION 223 BNSS, 2023:
STRICT RULES FOR THIS TEMPLATE:
- Output ONLY the complete Court Complaint package below (Cause Title, Verbatim Complaint Paragraphs 1–12, Prayer, Verification, Page-Separated Section 145(1) Pre-Summoning Evidence Affidavit, List of Witnesses, and List of Documents).
- Replace all `{{...}}` instructions with facts from the record, and keep `[INSERT ...]` in ALL CAPS for any missing fact.
- Put `... COMPLAINANT` and `... ACCUSED PERSON(S)` on their own separate lines with leading `...` dots.

IN THE COURT OF THE LEARNED JUDICIAL MAGISTRATE FIRST CLASS (NI ACT), AT {{Populate District/Place or write `[INSERT DISTRICT / PLACE]`}}
COMPLAINT CASE NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Full Name, Constitution & Registered Address of Complainant}}
Through its Authorized Representative / Proprietor [INSERT NAME OF AUTHORIZED REPRESENTATIVE]
... COMPLAINANT

VERSUS

1. {{Populate Full Name & Registered Address of Accused No. 1 Company / Firm / Drawer}}
2. {{Populate Full Name & Address of Accused No. 2 Authorized Signatory / Active Director u/s 141 NI Act}}
... ACCUSED PERSON(S)

COMPLAINT UNDER SECTION 138 READ WITH SECTIONS 141 AND 142 OF THE NEGOTIABLE INSTRUMENTS ACT, 1881 READ WITH SECTION 210 AND SECTION 223 OF THE BHARATIYA NAGARIK SURAKSHA SANHITA, 2023

MOST RESPECTFULLY SHOWETH:

1. **DESCRIPTION & COMPETENCY OF COMPLAINANT:** That the Complainant is a legal entity having its office at {{Populate Complainant Address}}, and the present Complaint is being instituted through its Authorized Representative / Proprietor, Mr./Ms. [INSERT NAME OF AUTHORIZED REPRESENTATIVE], who is duly authorized vide Board Resolution / Letter of Authority dated [INSERT AUTHORITY DATE] to sign, verify, institute, and depose in the present proceedings, and is fully conversant with the facts and records of the case. The Complainant is the "payee" and "holder in due course" of the dishonoured cheque in question within the meaning of Section 142(1)(a) of the Negotiable Instruments Act, 1881.
2. **DESCRIPTION OF ACCUSED & MANDATORY AVERMENTS UNDER SECTION 141 NI ACT:** That Accused No. 1 is the drawer entity having its office at {{Populate Accused Address}}. Accused No. 2 is the Authorized Signatory who signed the cheque in question and was, at the time the offence was committed, in charge of and directly responsible to Accused No. 1 for the conduct of its day-to-day business and affairs within the meaning of Section 141(1) of the Negotiable Instruments Act, 1881 (*SMS Pharmaceuticals Ltd. v. Neeta Bhalla*, (2005) 8 SCC 89). Furthermore, the offence was committed with the active consent and connivance of Accused No. 2 within the meaning of Section 141(2) of the NI Act.
3. **COMMERCIAL TRANSACTION & LEGALLY ENFORCEABLE DEBT:** That in the ordinary course of business, the Accused approached the Complainant for the supply of goods/services, and the Complainant duly supplied the same against Invoice / Contract details {{Populate Invoice/Contract No. & Date from record}} for a total legally enforceable debt and liability of Rs. {{Populate Exact Cheque Amount}}/- (Rupees {{Populate Amount in Words}} Only) within the meaning of the Explanation to Section 138 of the Negotiable Instruments Act, 1881.
4. **ISSUANCE OF CHEQUE IN DISCHARGE OF LIABILITY:** That in discharge of the aforesaid legally enforceable debt and liability, the Accused issued Cheque No. {{Populate Cheque No.}} dated {{Populate Draw Date}} for an assured sum of Rs. {{Populate Exact Cheque Amount}}/- (Rupees {{Populate Amount in Words}} Only) drawn on {{Populate Drawee Bank & Branch}} in favour of the Complainant, with the categorical assurance that the said cheque would be honoured upon presentation.
5. **PRESENTATION OF CHEQUE [SEC 138 PROVISO (a)]:** That relying upon the assurances of the Accused, the Complainant presented the aforesaid Cheque No. {{Populate Cheque No.}} for encashment through its collecting banker, [INSERT COMPLAINANT'S COLLECTING BANK & BRANCH], on {{Populate Presentation Date}}, in accordance with Proviso (a) to Section 138 of the Negotiable Instruments Act, 1881.
6. **DISHONOUR OF CHEQUE & BANK RETURN MEMO:** That the aforesaid cheque was returned unpaid and dishonoured by the banker of the Accused vide Bank Return Memo dated {{Populate Return Memo Date}} with the remarks "{{Populate Dishonour Reason}}", which Return Memo was received by the Complainant from its banker on {{Populate Return Memo Receipt Date or write `[INSERT RETURN MEMO RECEIPT DATE]`}}.
7. **SERVICE OF STATUTORY DEMAND NOTICE WITHIN 30 DAYS [SEC 138 PROVISO (b)]:** That thereafter, within the statutory period of 30 (thirty) days from the receipt of intimation of dishonour from the bank (excluding the day of receipt in terms of Section 9 of the General Clauses Act, 1897 and *Econ Antri Ltd. v. Rom Industries Ltd.*), the Complainant through its Counsel dispatched a Statutory Legal Demand Notice dated {{Populate Notice Date}} via Speed Post / Registered Post A.D. calling upon the Accused to pay the dishonoured cheque amount of Rs. {{Populate Exact Cheque Amount}}/- within 15 (fifteen) clear days of the receipt thereof.
8. **DELIVERY OF NOTICE, EXPIRY OF 15-DAY CURE PERIOD & ACCRUAL OF CAUSE OF ACTION [SEC 138 PROVISO (c)]:** That the aforesaid Statutory Demand Notice was duly served upon the Accused on [INSERT NOTICE DELIVERY DATE] as evidenced by the official Postal Tracking Report. Despite due service of the Statutory Demand Notice, the Accused failed and neglected to make payment of the dishonoured cheque amount within the mandatory period of 15 (fifteen) clear days, which expired on [INSERT 15TH DAY EXPIRY DATE]. Consequently, the cause of action to institute the present Complaint accrued on the 16th day, i.e., on [INSERT 16TH DAY CAUSE OF ACTION DATE], in terms of *Yogendra Pratap Singh v. Savitri Pandey*, (2014) 10 SCC 713.
9. **STATUTORY PRESUMPTION UNDER SECTIONS 118 & 139 NI ACT:** That under Sections 118(a) and 139 of the Negotiable Instruments Act, 1881, there is a mandatory statutory presumption that the cheque in question was drawn for consideration and issued by the Accused in discharge of a legally enforceable debt and liability.
10. **LIMITATION COMPLIANCE UNDER SECTION 142(1)(b) NI ACT:** That the present Complaint is being filed within the statutory limitation period of 1 (one) calendar month from the date on which the cause of action arose under Section 142(1)(b) read with Proviso (c) to Section 138 of the Negotiable Instruments Act, 1881.
11. **TERRITORIAL JURISDICTION UNDER SECTION 142(2)(a) NI ACT:** That the dishonoured cheque was delivered for collection through the bank account maintained by the Complainant with its collecting banker, [INSERT COMPLAINANT'S COLLECTING BANK & BRANCH], which is situated within the local territorial limits of this Hon'ble Court. Accordingly, this Hon'ble Court has the requisite territorial jurisdiction to entertain and try the present Complaint under Section 142(2)(a) of the Negotiable Instruments Act, 1881 (*Bridgestone India Pvt. Ltd. v. Inderpal Singh*, (2016) 2 SCC 75).
12. **MANDATORY DISCLOSURE PER DAMODAR S. PRABHU V. SAYED BABALAL H., (2010) 5 SCC 663:** That the Complainant categorically declares and affirms that no other criminal complaint has been filed or is pending before this Hon'ble Court or any other Court in India between the parties in respect of the dishonour of the aforesaid Cheque No. {{Populate Cheque No.}} dated {{Populate Draw Date}}.

PRAYER:
It is, therefore, most respectfully prayed that this Hon'ble Court may graciously be pleased to:
(a) Issue notice to the Accused in compliance with the First Proviso to Section 223(1) of the Bharatiya Nagarik Suraksha Sanhita, 2023 and take cognizance of the offence committed by the Accused under Section 138 read with Sections 141 and 142 of the Negotiable Instruments Act, 1881;
(b) Issue summons and process against the Accused under Section 227 of the Bharatiya Nagarik Suraksha Sanhita, 2023 and try the Accused in accordance with the summary trial procedure under Section 143 of the NI Act read with Sections 283 to 288 of the BNSS, 2023;
(c) Direct the Accused to pay interim compensation to the Complainant to the extent of 20% of the cheque amount under Section 143A of the Negotiable Instruments Act, 1881;
(d) Convict and sentence the Accused to imprisonment for a term extending to 2 (two) years and impose a fine extending to twice the amount of the cheque under Section 138 of the NI Act, and award appropriate compensation to the Complainant out of the fine amount under Section 395 of the Bharatiya Nagarik Suraksha Sanhita, 2023; and
(e) Pass such other or further order(s) as this Hon'ble Court may deem fit and proper in the facts and circumstances of the case and in the interest of justice.

Place: {{Populate Place or write `[INSERT PLACE]`}}
Date: [INSERT DATE]

COMPLAINANT

THROUGH

[NAME OF ADVOCATE]
Advocate — Counsel for the Complainant
Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]

VERIFICATION:
Verified at {{Populate Place or write `[INSERT PLACE]`}} on this [INSERT DAY] day of [INSERT MONTH], 2026 that the contents of Paragraphs 1 to 12 of the above Complaint are true and correct to my personal knowledge and belief derived from the official records of the Complainant maintained in the ordinary course of business, and nothing material has been concealed therefrom.

COMPLAINANT

---
IN THE COURT OF THE LEARNED JUDICIAL MAGISTRATE FIRST CLASS (NI ACT), AT {{Populate District/Place or write `[INSERT DISTRICT / PLACE]`}}
COMPLAINT CASE NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Complainant Name}}
... COMPLAINANT

VERSUS

{{Populate Accused Name(s)}}
... ACCUSED PERSON(S)

PRE-SUMMONING EVIDENCE BY WAY OF AFFIDAVIT OF THE COMPLAINANT UNDER SECTION 145(1) OF THE NEGOTIABLE INSTRUMENTS ACT, 1881

I, [INSERT NAME OF DEPONENT], S/o [INSERT FATHER'S NAME], aged about [INSERT AGE] years, Authorized Representative / Proprietor of the Complainant, having office at [INSERT COMPLETE ADDRESS], do hereby solemnly affirm and declare on oath as under:

1. **COMPETENCY OF DEPONENT:** That I am the Authorized Representative / Proprietor of the Complainant in the above-captioned case and am well conversant with the facts and circumstances of the case on the basis of official records maintained by the Complainant. I am competent to swear and depose the present Affidavit under Section 145(1) of the Negotiable Instruments Act, 1881. The Copy of the Board Resolution / Authority Letter is exhibited hereto as **Ex. CW-1/1**.
2. **ADOPTION OF COMPLAINT AVERMENTS:** That the accompanying Complaint under Section 138 read with Sections 141 and 142 of the Negotiable Instruments Act, 1881 has been drafted by my Counsel under my instructions. I adopt and reiterate the contents of Paragraphs 1 to 12 of the accompanying Complaint as part and parcel of my examination-in-chief by way of this Affidavit, the same not being repeated herein for the sake of brevity.
3. **EXHIBITION OF PRIMARY DOCUMENTS:** That the Invoice / Statement of Account evidencing the legally enforceable debt of Rs. {{Populate Exact Cheque Amount}}/- is exhibited as **Ex. CW-1/2**. The Original Dishonoured Cheque No. {{Populate Cheque No.}} dated {{Populate Draw Date}} for Rs. {{Populate Exact Cheque Amount}}/- is exhibited as **Ex. CW-1/3**. The Original Bank Return Memo dated {{Populate Return Memo Date}} is exhibited as **Ex. CW-1/4**. The Office Copy of the Statutory Legal Demand Notice dated {{Populate Notice Date}} is exhibited as **Ex. CW-1/5**. The Original Postal Receipt(s) and Internet Tracking Report along with the mandatory Certificate under Section 63 of the Bharatiya Sakshya Adhiniyam, 2023 (earlier Section 65B IEA) are exhibited collectively as **Ex. CW-1/6 (Colly)**.
4. **NON-PAYMENT & LIMITATION:** That the Accused have failed to make payment of the dishonoured cheque amount within 15 clear days of service of the Statutory Demand Notice, and the Complaint has been instituted within statutory limitation.

DEPONENT

VERIFICATION:
Verified at {{Populate Place or write `[INSERT PLACE]`}} on this [INSERT DAY] day of [INSERT MONTH], 2026 that the contents of Paragraphs 1 to 4 of my above Evidence Affidavit are true and correct to my knowledge and belief, and nothing material has been concealed therefrom.

DEPONENT

---
LIST OF WITNESSES
1. Mr./Ms. [INSERT NAME OF COMPLAINANT WITNESS], Complainant / Authorized Representative of the Complainant.
2. Concerned Bank Official / Record Clerk from [INSERT COMPLAINANT'S COLLECTING BANK & BRANCH], along with certified bank records (if required).
3. Concerned Bank Official / Record Clerk from {{Populate Drawee Bank & Branch}}, along with account opening form and specimen signatures of the Accused (if required).
4. Any other witness with the prior permission of this Hon'ble Court.

LIST OF DOCUMENTS ATTACHED WITH THE COMPLAINT
| S.No. | Description of Document | Exhibit Mark | Original / Copy |
| :--- | :--- | :--- | :--- |
| 1. | Board Resolution / Letter of Authority | Ex. CW-1/1 | Copy / Original |
| 2. | Tax Invoice / Ledger Statement | Ex. CW-1/2 | Office Copy |
| 3. | Original Cheque No. {{Populate Cheque No.}} dated {{Populate Draw Date}} for Rs. {{Populate Exact Cheque Amount}}/- | Ex. CW-1/3 | Original |
| 4. | Original Bank Return Memo dated {{Populate Return Memo Date}} | Ex. CW-1/4 | Original |
| 5. | Signed Office Copy of Statutory Legal Demand Notice dated {{Populate Notice Date}} | Ex. CW-1/5 | Office Copy |
| 6. | Original Postal Receipt(s), Tracking Report & Sec 63 BSA Certificate | Ex. CW-1/6 | Original |

Place: {{Populate Place or write `[INSERT PLACE]`}}
Date: [INSERT DATE]

[NAME OF ADVOCATE]
Advocate — Counsel for the Complainant
Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]
""",

    "Sec 528 BNSS (482 CrPC) Quashing Petition": """
DRAFTING BLUEPRINT — HIGH COURT QUASHING PETITION UNDER SECTION 528 OF THE BHARATIYA NAGARIK SURAKSHA SANHITA, 2023 (EARLIER SECTION 482 CRPC):
STRICT RULES FOR THIS TEMPLATE:
- Output ONLY the complete High Court Quashing Petition package below. Never output any `{{...}}` instructions.
- DYNAMIC STATE & HIGH COURT MAPPING: Identify the State/UT from the record and use the exact official High Court title and State Respondent name (e.g., "IN THE HIGH COURT OF PUNJAB AND HARYANA AT CHANDIGARH" & "State of Haryana"; "IN THE HIGH COURT OF DELHI AT NEW DELHI" & "State of NCT of Delhi").
- Put `... PETITIONER(S)` and `... RESPONDENT(S)` on their own separate lines with leading `...` dots.

IN THE HIGH COURT OF {{Populate Official High Court Title, e.g., PUNJAB AND HARYANA AT CHANDIGARH or DELHI AT NEW DELHI}}
EXTRAORDINARY CRIMINAL JURISDICTION
CRIMINAL MISC. PETITION NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Full Name(s) & Address(es) of Petitioner(s) / Accused from record}}
... PETITIONER(S)

VERSUS

1. State of {{Populate State Name}} (Through Standing Counsel / Public Prosecutor)
2. {{Populate Full Name & Address of Complainant / Informant / Respondent No. 2}}
... RESPONDENT(S)

PETITION UNDER SECTION 528 OF THE BHARATIYA NAGARIK SURAKSHA SANHITA, 2023 (CORRESPONDING TO SECTION 482 OF THE CODE OF CRIMINAL PROCEDURE, 1973) SEEKING QUASHING OF {{Populate Impugned Proceeding Details: Complaint Case No. or FIR No. and Offence Sections}} PENDING BEFORE {{Populate Trial Court or Police Station}}, AND ALL CONSEQUENTIAL PROCEEDINGS ARISING THEREFROM.

MOST RESPECTFULLY SHOWETH:

1. **INVOCATION OF INHERENT JURISDICTION:** That by way of the present Petition under Section 528 of the Bharatiya Nagarik Suraksha Sanhita, 2023 (corresponding to Section 482 of the erstwhile Code of Criminal Procedure, 1973), the Petitioner(s) invoke the inherent and extraordinary jurisdiction of this Hon'ble Court to prevent manifest abuse of the process of the Court and to secure the ends of justice, seeking quashing of the impugned proceedings and all consequential orders arising therefrom.

2. **SUBSTANTIAL QUESTIONS OF LAW INVOLVED:**
That the present Petition raises the following substantial Questions of Law of public and statutory importance:
- **QUESTION A:** {{Formulate the primary question of law from the audit findings with exact statutory provisions and Supreme Court precedent}}.
- **QUESTION B:** {{Formulate the second question of law from the audit findings—such as omnibus notice defect per Suman Sethi, or civil dispute cloaked as criminal offence per G. Sagar Suri v. State of U.P., (2000) 2 SCC 636}}.
- **QUESTION C:** {{Formulate the third question of law from the audit findings—such as truncated cure window per Yogendra Pratap Singh, or absence of mens rea ab initio per Hridaya Ranjan Prasad Verma v. State of Bihar, (2000) 4 SCC 168}}.
- **QUESTION D:** Whether continuation of the impugned criminal proceedings against the Petitioner(s) despite express statutory bars on the face of the record constitutes a gross abuse of process warranting quashing under Section 528 of the BNSS, 2023 read with *State of Haryana v. Bhajan Lal*, 1992 Supp (1) SCC 335?

3. **BRIEF CHRONOLOGICAL FACTS OF THE CASE:**
3.1. **Background of Transaction / Dispute:** {{Set out the chronological background from the record with exact dates, contract/invoice references, and amounts}}.
3.2. **Core Factual & Statutory Events:** {{Set out the exact sequence of events—such as cheque issuance/presentation dates or FIR registration details—from the record}}.
3.3. **Statutory & Procedural Infirmities Apparent on Record:** {{Set out the specific admissions, timeline breaches, or legal defects identified in the audit}}.
3.4. **Impugned Proceeding:** That despite the aforesaid express legal bars apparent on the face of the record, the impugned proceeding was instituted, compelling the Petitioner(s) to approach this Hon'ble Court under Section 528 of the BNSS, 2023.

4. **GROUNDS FOR QUASHING:**
That the impugned criminal proceedings are manifestly illegal, without jurisdiction, and constitute a gross abuse of the criminal justice machinery on the following amongst other grounds:
- **GROUND A:** {{Set out the first major statutory ground from the audit with full Supreme Court citation and exact factual application}}.
- **GROUND B:** {{Set out the second major statutory ground from the audit with full Supreme Court citation and exact factual application}}.
- **GROUND C:** {{Set out the third major statutory ground from the audit with full Supreme Court citation and exact factual application}}.
- **GROUND D:** {{Set out the fourth major ground from the audit with full Supreme Court citation and exact factual application}}.
- **GROUND E: BECAUSE THE CASE FALLS SQUARELY WITHIN BHAJAN LAL AND PEPSI FOODS PARAMETERS:** That the uncontroverted allegations in the impugned record do not disclose the commission of any maintainable penal offence and are barred by express provisions of law, falling squarely within Categories (1), (3), (6), and (7) of *State of Haryana v. Bhajan Lal*, 1992 Supp (1) SCC 335 and *Pepsi Foods Ltd. v. Special Judicial Magistrate*, (1998) 5 SCC 749.

5. **MANDATORY NON-FILING DECLARATION:**
That the Petitioner(s) have not filed any other similar petition seeking quashing of the impugned proceedings either before this Hon'ble Court, the Hon'ble Supreme Court of India, or any other Court in India, and the Petitioner(s) have no other equally efficacious alternative remedy available in law.

PRAYER:
In light of the facts and grounds stated hereinabove, it is most respectfully prayed that this Hon'ble Court may graciously be pleased to:
(a) Call for the records and quash the impugned {{Populate FIR No. or Complaint Case No. and Court/Police Station}} and all consequential orders and proceedings arising therefrom qua the Petitioner(s);
(b) Grant an *ad-interim ex-parte* stay of all further proceedings and coercive steps against the Petitioner(s) during the pendency and final disposal of the present Petition; and
(c) Pass such other or further order(s) as this Hon'ble Court may deem fit and proper in the interest of justice.

Place: {{Populate Place}}
Date: [INSERT DATE]

PETITIONER(S)

THROUGH

[NAME OF ADVOCATE]
Advocate — Counsel for the Petitioner(s)
Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]

---
IN THE HIGH COURT OF {{Populate Official High Court Title}}
CRIMINAL MISC. PETITION NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Petitioner Name(s)}}
... PETITIONER(S)

VERSUS

State of {{Populate State Name}} & Anr.
... RESPONDENT(S)

SUPPORTING AFFIDAVIT

I, [INSERT NAME OF DEPONENT / PETITIONER], S/o [INSERT FATHER'S NAME], aged about [INSERT AGE] years, R/o [INSERT COMPLETE ADDRESS], do hereby solemnly affirm and state on oath as under:

1. **COMPETENCY OF DEPONENT:** That I am the Petitioner / Authorized Representative of the Petitioner in the accompanying Petition under Section 528 of the Bharatiya Nagarik Suraksha Sanhita, 2023 and am well conversant with the facts and records of the case, and am competent to swear the present Affidavit.
2. **ADOPTION OF PETITION CONTENTS:** That the accompanying Petition under Section 528 of the BNSS, 2023 has been drafted by my Counsel under my instructions, and the contents of Paragraphs 1 to 5 thereof have been read over and explained to me, which are true and correct to my knowledge based on official records and legal advice believed to be true.
3. **CERTIFICATION OF ANNEXURES:** That the annexures annexed to the accompanying Petition are true copies of their respective originals.

DEPONENT

VERIFICATION:
Verified at {{Populate Place}} on this [INSERT DAY] day of [INSERT MONTH], 2026 that the contents of Paragraphs 1 to 3 of my above Affidavit are true and correct to my knowledge and belief, and nothing material has been concealed therefrom.

DEPONENT
""",

    "Anticipatory / Regular Bail Application (Sec 482 / 483 BNSS)": """
DRAFTING BLUEPRINT — APPLICATION FOR ANTICIPATORY BAIL (SECTION 482 BNSS) OR REGULAR BAIL (SECTION 483 BNSS):
STRICT RULES FOR THIS TEMPLATE:
- Output ONLY the complete Court Bail Application package below. Never output any `{{...}}` instructions.
- SELECT EXACT PROVISION (NO SLASHES): If the Applicant apprehends arrest and is not in custody, draft strictly under **SECTION 482 OF THE BHARATIYA NAGARIK SURAKSHA SANHITA, 2023 (ANTICIPATORY BAIL)** and have the Applicant personally swear the Supporting Affidavit. If the Applicant is already in custody, draft strictly under **SECTION 483 OF THE BHARATIYA NAGARIK SURAKSHA SANHITA, 2023 (REGULAR BAIL)**.
- Put `... APPLICANT / ACCUSED` and `... RESPONDENT / STATE` on their own separate lines with leading `...` dots.

IN THE COURT OF THE LEARNED SESSIONS JUDGE AT {{Populate District & State, e.g., FARIDABAD, HARYANA}}
BAIL APPLICATION NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Full Name of Applicant / Accused}}, S/o [INSERT FATHER'S NAME], Aged about [INSERT AGE] years,
R/o [INSERT COMPLETE RESIDENTIAL ADDRESS]
... APPLICANT / ACCUSED

VERSUS

State of {{Populate State Name}}
(Through SHO, Police Station {{Populate Police Station Name}})
... RESPONDENT / STATE

FIR No.: {{Populate FIR No. or write `[INSERT FIR NO.]`}}
Dated: {{Populate FIR Date or write `[INSERT FIR DATE]`}}
Under Section(s): {{Populate Offence Sections, e.g., Section 318(4) of the Bharatiya Nyaya Sanhita, 2023}}
Police Station: {{Populate Police Station Name}}

APPLICATION UNDER SECTION {{Populate 482 or 483}} OF THE BHARATIYA NAGARIK SURAKSHA SANHITA, 2023 (CORRESPONDING TO SECTION {{Populate 438 or 439}} OF THE ERSTWHILE CODE OF CRIMINAL PROCEDURE, 1973) ON BEHALF OF THE APPLICANT ABOVE-NAMED SEEKING GRANT OF {{Populate ANTICIPATORY BAIL or REGULAR BAIL}}

MOST RESPECTFULLY SHOWETH:

1. **PRELIMINARY SUBMISSION & LIBERTY INVOCATION:** That the Applicant above-named is a law-abiding citizen having deep roots in society and permanent residence at [INSERT COMPLETE RESIDENTIAL ADDRESS], and is constrained to approach this Hon'ble Court seeking protection of personal liberty guaranteed under Article 21 of the Constitution of India in connection with FIR No. {{Populate FIR No.}} dated {{Populate FIR Date}} registered at Police Station {{Populate Police Station Name}} under {{Populate Offence Sections}}.
2. **BRIEF CASE OF THE PROSECUTION AS PER FIR:** That the impugned FIR came to be registered on the complaint of {{Populate Complainant/Informant Name}} alleging inter alia that {{Summarize the core allegations, dates, and events stated in the FIR/record accurately}}.
3. **FALSE IMPLICATION & DEFENSE VERSION OF THE APPLICANT:** That the Applicant is wholly innocent and has been falsely implicated in the present matter with an ulterior motive to exert pressure and settle a purely civil and commercial dispute through the machinery of criminal law. {{Set out the Applicant's factual defense, absence of mens rea ab initio per Hridaya Ranjan Prasad Verma v. State of Bihar, (2000) 4 SCC 168, and chronological truth from the record}}.
4. **NON-COMPLIANCE WITH MANDATORY SAFEGUARDS UNDER SECTION 35(3) BNSS (EARLIER SECTION 41A CRPC):** That where the alleged offence(s) carry a maximum punishment of up to 7 (seven) years, mechanical arrest without recording justifiable reasons under Section 35(1)(b) BNSS and without first serving a mandatory Notice of Appearance under Section 35(3) of the Bharatiya Nagarik Suraksha Sanhita, 2023 directly contravenes the binding directions of the Hon'ble Supreme Court in *Arnesh Kumar v. State of Bihar*, (2014) 8 SCC 273 and *Satender Kumar Antil v. Central Bureau of Investigation*, (2022) 10 SCC 51.
5. **NO REQUIREMENT OF CUSTODIAL INTERROGATION & DOCUMENTARY NATURE OF EVIDENCE:** That the entire case of the prosecution rests upon documentary/electronic evidence which is already in the possession of the Complainant/Investigating Agency or which the Applicant is ready and willing to produce forthwith. Consequently, custodial interrogation or prolonged detention of the Applicant is neither warranted nor necessary for fair investigation (*Sushila Aggarwal v. State (NCT of Delhi)*, (2020) 5 SCC 1; *Gurbaksh Singh Sibbia v. State of Punjab*, (1980) 2 SCC 565).
6. **ABSENCE OF ESSENTIAL INGREDIENTS OF ALLEGED OFFENCE:** That even taking the allegations in the FIR at face value, the essential statutory ingredients of {{Populate Offence Sections}} are wholly absent, and a predominantly civil dispute has been given the colour of a criminal offence (*Lalita Kumari v. Govt. of U.P.*, (2014) 2 SCC 1; *G. Sagar Suri v. State of U.P.*, (2000) 2 SCC 636).
7. **SATISFACTION OF THE TRIPLE TEST FOR BAIL:** That the Applicant fully satisfies the Triple Test for grant of bail laid down by the Hon'ble Supreme Court: (i) **No Flight Risk:** The Applicant is a permanent resident of {{Populate City/District}} with family and property ties and has no likelihood of absconding or fleeing from justice; (ii) **No Tampering with Evidence:** All material evidence is documentary in nature and beyond any scope of tampering; and (iii) **No Influencing of Witnesses:** The Applicant undertakes not to directly or indirectly contact, induce, or threaten any prosecution witness.
8. **CLEAN ANTECEDENTS:** That the Applicant has clean antecedents and has never been convicted in any criminal case by any Court of Law.
9. **UNDERTAKING TO COOPERATE WITH INVESTIGATION & ABIDE BY STATUTORY CONDITIONS:** That the Applicant undertakes to join and cooperate with the investigation as and when called upon by the Investigating Officer, to furnish sound surety to the satisfaction of this Hon'ble Court / Arresting Officer, and to abide by all conditions imposed under Section {{Populate 482(2) or 483}} of the BNSS, 2023.
10. **BAIL IS THE RULE AND JAIL IS THE EXCEPTION:** That as reiterated by the Hon'ble Supreme Court from *State of Rajasthan v. Balchand*, (1977) 4 SCC 308 to *Satender Kumar Antil v. CBI*, (2022) 10 SCC 51, pre-trial detention is not meant to be punitive and *"Bail is the rule, while jail is the exception"*.
11. **MANDATORY DISCLOSURE OF PRIOR BAIL APPLICATIONS:** That no other application for {{Populate Anticipatory or Regular}} Bail in the present FIR has been filed or is pending before this Hon'ble Court, the Hon'ble High Court, or the Hon'ble Supreme Court of India, save as disclosed herein: NIL.

PRAYER:
In view of the facts and submissions made hereinabove, it is most respectfully prayed that this Hon'ble Court may graciously be pleased to:
(a) Grant {{Populate Anticipatory Bail under Section 482 BNSS or Regular Bail under Section 483 BNSS}} to the Applicant in connection with FIR No. {{Populate FIR No.}} dated {{Populate FIR Date}} registered at Police Station {{Populate Police Station Name}} under {{Populate Offence Sections}}, on such terms and conditions as this Hon'ble Court may deem fit and proper;
(b) Grant *ad-interim* protection from arrest / coercive action to the Applicant pending final disposal of the present Bail Application; and
(c) Pass such other or further order(s) as this Hon'ble Court may deem fit and proper in the interest of justice and personal liberty.

Place: {{Populate City/Place}}
Date: [INSERT DATE]

APPLICANT / ACCUSED

THROUGH

[NAME OF ADVOCATE]
Advocate — Counsel for the Applicant
Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]

---
IN THE COURT OF THE LEARNED SESSIONS JUDGE AT {{Populate District & State}}
BAIL APPLICATION NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Applicant Name}}
... APPLICANT / ACCUSED

VERSUS

State of {{Populate State Name}}
... RESPONDENT / STATE

SUPPORTING AFFIDAVIT

I, {{Populate Applicant Name}}, S/o [INSERT FATHER'S NAME], aged about [INSERT AGE] years, R/o [INSERT COMPLETE RESIDENTIAL ADDRESS], do hereby solemnly affirm and declare on oath as under:

1. **COMPETENCY OF DEPONENT:** That I am the Applicant in the accompanying Bail Application under Section {{Populate 482 or 483}} of the Bharatiya Nagarik Suraksha Sanhita, 2023 and am well conversant with the facts and circumstances of the case, and am competent to swear the present Affidavit.
2. **ADOPTION OF APPLICATION CONTENTS:** That the accompanying Bail Application has been drafted by my Counsel under my instructions, and the contents of Paragraphs 1 to 11 thereof are true and correct to my knowledge and belief based on records and legal advice believed to be true.
3. **NON-FILING AFFIRMATION:** That no other bail application on behalf of the Applicant in respect of the subject FIR is pending before any Court in India.

DEPONENT

VERIFICATION:
Verified at {{Populate City/Place}} on this [INSERT DAY] day of [INSERT MONTH], 2026 that the contents of Paragraphs 1 to 3 of my above Affidavit are true and correct to my knowledge and belief, and nothing material has been concealed therefrom.

DEPONENT
""",

    "Civil Recovery Notice / Order XXXVII Summary Suit Draft": """
DRAFTING BLUEPRINT — SUMMARY SUIT PLAINT UNDER ORDER XXXVII OF THE CODE OF CIVIL PROCEDURE, 1908 (WITH SECTION 80 NI ACT INTEREST):
STRICT RULES FOR THIS TEMPLATE:
- Output ONLY the complete Order XXXVII Summary Suit Plaint package below. Never output any `{{...}}` instructions.
- Put `... PLAINTIFF` and `... DEFENDANT` on their own separate lines with leading `...` dots.

IN THE COURT OF THE LEARNED DISTRICT JUDGE / SENIOR CIVIL JUDGE AT {{Populate District/Place}}
SUMMARY CIVIL SUIT NO. ________ OF 2026
(SUIT UNDER ORDER XXXVII OF THE CODE OF CIVIL PROCEDURE, 1908)

IN THE MATTER OF:
{{Populate Full Name, Constitution & Registered Address of Plaintiff / Payee}}
Through its Authorized Representative / Proprietor [INSERT NAME OF AUTHORIZED REPRESENTATIVE]
... PLAINTIFF

VERSUS

{{Populate Full Name, Constitution & Registered Address of Defendant / Drawer Company}}
... DEFENDANT

SUIT UNDER ORDER XXXVII OF THE CODE OF CIVIL PROCEDURE, 1908 FOR RECOVERY OF RS. {{Populate Principal Amount}}/- (RUPEES {{Populate Amount in Words}} ONLY) ALONG WITH STATUTORY INTEREST @ 18% PER ANNUM UNDER SECTION 80 OF THE NEGOTIABLE INSTRUMENTS ACT, 1881 AND PENDENTE LITE AND FUTURE INTEREST UNDER SECTION 34 CPC

MOST RESPECTFULLY SHOWETH:

1. **DESCRIPTION & COMPETENCY OF PLAINTIFF:** That the Plaintiff is a legal entity having its office at {{Populate Plaintiff Address}} and is engaged in commercial supply/operations. The present Suit is being instituted through Mr./Ms. [INSERT NAME OF AUTHORIZED REPRESENTATIVE], who is duly authorized to sign, verify, and institute the present Plaint under Order VI Rule 14 / Order XXIX Rule 1 of the Code of Civil Procedure, 1908.
2. **DESCRIPTION OF DEFENDANT:** That the Defendant, {{Populate Defendant Name}}, has its registered office at {{Populate Defendant Address}}, and can be served with the summons for appearance under Order XXXVII Rule 2 of the Code of Civil Procedure, 1908 at the said address.
3. **COMMERCIAL SUPPLY & LIQUIDATED DEBT:** That pursuant to orders placed by the Defendant, the Plaintiff supplied goods/services under {{Populate Invoice/Contract Details & Date}} for an agreed and liquidated sum of Rs. {{Populate Principal Amount}}/- (Rupees {{Populate Amount in Words}} Only). The Defendant duly received and accepted the same without any contemporaneous protest or demur.
4. **ISSUANCE OF NEGOTIABLE INSTRUMENT / WRITTEN CONTRACT:** That in acknowledgement and discharge of the aforesaid liquidated commercial debt, the Defendant executed/issued {{Populate Cheque / Instrument / Contract Details}} for a sum of Rs. {{Populate Principal Amount}}/- (Rupees {{Populate Amount in Words}} Only) in favour of the Plaintiff.
5. **DISHONOUR / DEFAULT IN PAYMENT:** That despite presentation and demand, the Defendant defaulted and failed to discharge the liquidated liability of Rs. {{Populate Principal Amount}}/-.
6. **SUBSISTING CIVIL LIABILITY ON LIQUIDATED INSTRUMENT:** That notwithstanding any technical timeline governing summary criminal prosecution, the written instrument/contract constitutes an unconditional acknowledgement of liquidated debt which remains unpaid despite demand.
7. **STATUTORY ENTITLEMENT TO INTEREST @ 18% PER ANNUM:** That the Plaintiff is statutorily and contractually entitled to recover interest on the principal amount of Rs. {{Populate Principal Amount}}/- at the rate of **18% (eighteen percent) per annum** in terms of Section 80 of the Negotiable Instruments Act, 1881 read with Section 34 of the Code of Civil Procedure, 1908, which accrued interest up to the date of filing of the present Suit amounts to Rs. [INSERT QUANTIFIED INTEREST AMOUNT UP TO DATE OF FILING]/-, making an aggregate liquidated claim of Rs. [INSERT TOTAL OF PRINCIPAL PLUS INTEREST]/-.
8. **MANDATORY STATUTORY AVERMENT UNDER ORDER XXXVII RULE 2(1)(b) OF THE CODE OF CIVIL PROCEDURE, 1908:** That the Plaintiff institutes the present Suit under the summary procedure enshrined in Order XXXVII of the Code of Civil Procedure, 1908, as the suit seeks only to recover a debt or liquidated demand in money payable by the Defendant with interest arising on a written contract and/or dishonoured Negotiable Instrument. **The Plaintiff specifically avers in compliance with Order XXXVII Rule 2(1)(b) of the Code of Civil Procedure, 1908 that no relief which does not fall within the ambit of Order XXXVII Rule 2 CPC has been claimed in the present Plaint**, and the title of the Suit has been specifically superscribed *"Under Order XXXVII of the Code of Civil Procedure, 1908"*.
9. **CAUSE OF ACTION:** That the cause of action for filing the present Suit first arose on {{Populate Transaction/Contract Date}} when the commercial transaction was executed; it further arose on {{Populate Cheque/Default/Notice Dates}} when the Defendant defaulted in payment; and the cause of action is continuing from day to day as the liquidated debt remains unpaid.
10. **TERRITORIAL & PECUNIARY JURISDICTION UNDER SECTION 20 CPC:** That the Defendant carries on business and/or the cause of action arose at {{Populate City/Place}}, within the local territorial limits of this Hon'ble Court, and the value of the Suit falls within the pecuniary jurisdiction of this Hon'ble Court under Section 20 of the Code of Civil Procedure, 1908.
11. **LIMITATION:** That the present Suit is instituted within the statutory limitation period of 3 (three) years prescribed under the Schedule to the Limitation Act, 1963.
12. **VALUATION & COURT FEE:** That the value of the Suit for the purposes of court fee and jurisdiction is fixed at Rs. [INSERT TOTAL SUIT VALUATION]/-, on which the requisite *ad-valorem* Court Fee of Rs. [INSERT COURT FEE AMOUNT]/- has been affixed hereto.

PRAYER:
It is, therefore, most respectfully prayed that this Hon'ble Court may graciously be pleased to:
(a) Pass a Summary Money Decree under Order XXXVII of the Code of Civil Procedure, 1908 in favour of the Plaintiff and against the Defendant for the principal sum of **Rs. {{Populate Principal Amount}}/- (Rupees {{Populate Amount in Words}} Only)** together with accrued interest of Rs. [INSERT QUANTIFIED INTEREST]/- @ 18% per annum up to the date of filing of the Suit;
(b) Award *pendente lite* and future interest @ 18% per annum on the decreetal amount from the date of institution of the Suit till actual and final realization under Section 80 of the NI Act read with Section 34 of the Code of Civil Procedure, 1908;
(c) Award the entire costs of the Suit including Court Fees and Pleader's Fee in favour of the Plaintiff and against the Defendant under Section 35 of the Code of Civil Procedure, 1908; and
(d) Pass such other or further order(s) as this Hon'ble Court may deem fit and proper in the interest of justice.

Place: {{Populate City/Place}}
Date: [INSERT DATE]

PLAINTIFF

THROUGH

[NAME OF ADVOCATE]
Advocate — Counsel for the Plaintiff
Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]

VERIFICATION (UNDER ORDER VI RULE 15 OF THE CODE OF CIVIL PROCEDURE, 1908):
Verified at {{Populate City/Place}} on this [INSERT DAY] day of [INSERT MONTH], 2026 that the contents of Paragraphs 1 to 5 and 9 of the above Plaint are true and correct to my personal knowledge derived from the official records of the Plaintiff maintained in the ordinary course of business, and the contents of Paragraphs 6 to 8 and 10 to 12 are believed to be true on legal advice received, and the last paragraph is the humble Prayer before this Hon'ble Court.

PLAINTIFF

---
IN THE COURT OF THE LEARNED DISTRICT JUDGE / SENIOR CIVIL JUDGE AT {{Populate District/Place}}
SUMMARY CIVIL SUIT NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Plaintiff Name}}
... PLAINTIFF

VERSUS

{{Populate Defendant Name}}
... DEFENDANT

AFFIDAVIT IN SUPPORT OF PLAINT UNDER ORDER VI RULE 15(4) OF THE CODE OF CIVIL PROCEDURE, 1908

I, [INSERT NAME OF DEPONENT], S/o [INSERT FATHER'S NAME], aged about [INSERT AGE] years, Authorized Representative / Proprietor of the Plaintiff, having office at [INSERT COMPLETE ADDRESS], do hereby solemnly affirm and declare on oath as under:

1. **COMPETENCY OF DEPONENT:** That I am the Authorized Representative / Proprietor of the Plaintiff in the above-captioned Summary Suit under Order XXXVII CPC and am well conversant with the facts and records of the case, and am competent to swear the present Affidavit.
2. **ADOPTION OF PLAINT AVERMENTS:** That the accompanying Plaint under Order XXXVII of the Code of Civil Procedure, 1908 has been drafted by my Counsel under my instructions, and the contents of Paragraphs 1 to 12 and the Verification clause thereof are true and correct to my knowledge based on official records and legal advice believed to be true.

DEPONENT

VERIFICATION:
Verified at {{Populate City/Place}} on this [INSERT DAY] day of [INSERT MONTH], 2026 that the contents of Paragraphs 1 and 2 of my above Affidavit are true and correct to my knowledge and belief, and nothing material has been concealed therefrom.

DEPONENT
""",

    "Civil Written Statement (Order VIII Rule 1 CPC — Defense)": """
DRAFTING BLUEPRINT — WRITTEN STATEMENT ON BEHALF OF THE DEFENDANT UNDER ORDER VIII RULE 1 OF THE CODE OF CIVIL PROCEDURE, 1908:
STRICT RULES FOR THIS TEMPLATE:
- Output ONLY the complete Civil Written Statement package below. Never output any `{{...}}` instructions.
- Put `... PLAINTIFF` and `... DEFENDANT` on their own separate lines with leading `...` dots in both the main Cause Title and the Supporting Affidavit Cause Title.

IN THE COURT OF THE LEARNED DISTRICT JUDGE / SENIOR CIVIL JUDGE AT {{Populate District/Place}}
CIVIL SUIT NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Full Name & Address of Plaintiff}}
... PLAINTIFF

VERSUS

{{Populate Full Name & Address of Defendant}}
... DEFENDANT

WRITTEN STATEMENT ON BEHALF OF THE DEFENDANT UNDER ORDER VIII RULE 1 OF THE CODE OF CIVIL PROCEDURE, 1908

MOST RESPECTFULLY SHOWETH:

PRELIMINARY OBJECTIONS:
At the very outset, the Defendant raises the following Preliminary Objections which go to the root of the maintainability of the present Suit and warrant rejection/dismissal of the Plaint at the threshold:

1. **PLAINT LIABLE TO BE REJECTED UNDER ORDER VII RULE 11(a) & (d) CPC:** That a meaningful reading of the Plaint as a whole fails to disclose any real or subsisting cause of action against the answering Defendant, and the Suit as framed is expressly barred by law within the meaning of Order VII Rule 11(a) and (d) of the Code of Civil Procedure, 1908 (*Dahiben v. Arvindbhai Kalyanji Bhanusali*, (2020) 7 SCC 366; *T. Arivandandam v. T.V. Satyapal*, (1977) 4 SCC 467).
2. **BAR OF LIMITATION UNDER SECTION 3 OF THE LIMITATION ACT, 1963:** {{Set out the exact limitation calculation from the record—such as contract/cause of action date vs. suit filing date exceeding the 3-year period under Article 55 of the Schedule to the Limitation Act, 1963—rendering the Suit patently time-barred under Section 3 of the Limitation Act, 1963}}.
3. **BAR OF SUIT IN VIEW OF MANDATORY ARBITRATION AGREEMENT UNDER SECTION 8 OF THE ARBITRATION AND CONCILIATION ACT, 1996:** {{If an arbitration clause is present in the record, set out the exact Clause No., Agreement Date, and Seat of Arbitration, and state how the Suit is barred under Section 8 of the Arbitration and Conciliation Act, 1996; otherwise state that the Suit is barred by contractual terms agreed between the parties}}.
4. **SUPPRESSION OF MATERIAL FACTS (*SUPPRESSIO VERI, SUGGESTIO FALSI*):** That the Plaintiff has approached this Hon'ble Court with unclean hands and has deliberately suppressed material facts and documents vital to the adjudication of the dispute, disentitling the Plaintiff to any equitable or discretionary relief (*S.P. Chengalvaraya Naidu v. Jagannath*, (1994) 1 SCC 1). [INSERT SPECIFIC MATERIAL FACTS / PAYMENTS / CORRESPONDENCE SUPPRESSED BY THE PLAINTIFF].
5. **LACK OF TERRITORIAL / PECUNIARY JURISDICTION & DEFICIENT COURT FEE:** That this Hon'ble Court lacks territorial/pecuniary jurisdiction under Section 20 of the Code of Civil Procedure, 1908, and the Suit has been arbitrarily valued without affixing requisite *ad-valorem* Court Fee under Order VII Rule 11(b) and (c) CPC.
6. **MISJOINDER AND NON-JOINDER OF NECESSARY PARTIES UNDER ORDER I RULE 9 CPC:** That the Suit is bad for misjoinder of improper parties and non-joinder of necessary parties in terms of Order I Rule 9 of the Code of Civil Procedure, 1908.

PARAWISE REPLY ON MERITS:
Without prejudice to the Preliminary Objections set out hereinabove, the Defendant specifically traverses each allegation in the Plaint in accordance with Order VIII Rules 3 and 5 of the Code of Civil Procedure, 1908. Save and except what is expressly admitted hereinbelow as a matter of record, every allegation in the Plaint is denied in toto:

1. **Reply to Para 1 of the Plaint:** That the contents of Para 1 of the Plaint regarding the description of the Plaintiff are denied for want of knowledge, and the Plaintiff is put to strict proof of the competency and authorization of the signatory under Order VI Rule 14 / Order XXIX Rule 1 CPC.
2. **Reply to Para 2 of the Plaint:** That the contents of Para 2 of the Plaint are admitted only to the extent of the name and registered office address of the answering Defendant; the rest of the averments are denied.
3. **Reply to Core Transaction & Liability Paragraphs of the Plaint:** {{Traverse the specific transaction, agreement date, property/plot details, and monetary claim of the Plaintiff from the record, denying all allegations of breach or liability}} [INSERT DEFENDANT'S SPECIFIC FACTUAL DEFENSE & DOCUMENTARY REFERENCES].
4. **Reply to Cause of Action, Jurisdiction, Limitation & Valuation Paragraphs:** That the contents of the paragraphs relating to Cause of Action, Jurisdiction, Limitation, and Valuation are denied as false, fabricated, and legally untenable. No subsisting cause of action ever accrued in favour of the Plaintiff and against the answering Defendant, and the Suit is hopelessly barred by limitation.
5. **Reply to the Prayer Clause:** That the Prayer clause of the Plaint is wholly misconceived, baseless, and the Plaintiff is not entitled to any decree, interest, or relief whatsoever against the answering Defendant.

PRAYER:
It is, therefore, most respectfully prayed that this Hon'ble Court may graciously be pleased to:
(a) Reject the Plaint under Order VII Rule 11 of the Code of Civil Procedure, 1908 and/or dismiss the Suit of the Plaintiff with exemplary and compensatory costs under Section 35 and Section 35A of the Code of Civil Procedure, 1908 in favour of the answering Defendant; and
(b) Pass such other or further order(s) as this Hon'ble Court may deem fit and proper in the facts and circumstances of the case.

Place: {{Populate City/Place}}
Date: [INSERT DATE]

DEFENDANT

THROUGH

[NAME OF ADVOCATE]
Advocate — Counsel for the Defendant
Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]

VERIFICATION (UNDER ORDER VI RULE 15 OF THE CODE OF CIVIL PROCEDURE, 1908):
Verified at {{Populate City/Place}} on this [INSERT DAY] day of [INSERT MONTH], 2026 that the contents of Preliminary Objections 1 to 6 are believed to be true on legal advice received, and the contents of Paragraphs 1 to 5 of the Parawise Reply on Merits are true and correct to my personal knowledge and belief derived from official records, and the last paragraph is the humble Prayer before this Hon'ble Court.

DEFENDANT

---
IN THE COURT OF THE LEARNED DISTRICT JUDGE / SENIOR CIVIL JUDGE AT {{Populate District/Place}}
CIVIL SUIT NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Plaintiff Name}}
... PLAINTIFF

VERSUS

{{Populate Defendant Name}}
... DEFENDANT

AFFIDAVIT IN SUPPORT OF WRITTEN STATEMENT UNDER ORDER VI RULE 15(4) OF THE CODE OF CIVIL PROCEDURE, 1908

I, [INSERT NAME OF DEPONENT], S/o [INSERT FATHER'S NAME], aged about [INSERT AGE] years, Authorized Representative of the Defendant, having office/residence at [INSERT COMPLETE ADDRESS], do hereby solemnly affirm and declare on oath as under:

1. **COMPETENCY OF DEPONENT:** That I am the Defendant / Authorized Representative of the Defendant in the above-captioned Suit and am well conversant with the facts and records of the case, and am competent to swear the present Affidavit.
2. **ADOPTION OF WRITTEN STATEMENT:** That the accompanying Written Statement under Order VIII Rule 1 of the Code of Civil Procedure, 1908 has been drafted by my Counsel under my instructions, and the contents of the Preliminary Objections, Parawise Reply on Merits, and Verification clause thereof are true and correct to my knowledge and belief.

DEPONENT

VERIFICATION:
Verified at {{Populate City/Place}} on this [INSERT DAY] day of [INSERT MONTH], 2026 that the contents of Paragraphs 1 and 2 of my above Affidavit are true and correct to my knowledge and belief, and nothing material has been concealed therefrom.

DEPONENT
""",

    "Temporary Injunction Application (Order XXXIX Rule 1 & 2 CPC)": """
DRAFTING BLUEPRINT — APPLICATION FOR AD-INTERIM EX-PARTE TEMPORARY INJUNCTION UNDER ORDER XXXIX RULES 1 AND 2 READ WITH SECTION 151 OF THE CODE OF CIVIL PROCEDURE, 1908:
STRICT RULES FOR THIS TEMPLATE:
- Output ONLY the complete Order XXXIX Rules 1 & 2 Temporary Injunction Application package below. Never output any `{{...}}` instructions.
- Identify clearly which party is seeking interim protection against dispossession/interference (e.g., if Alpha Infra is threatened with dispossession from Plot No. 45, array the party seeking protection as Applicant and the threatening party as Respondent, or match the Suit Cause Title accurately).
- Put `... PLAINTIFF / APPLICANT` and `... DEFENDANT / RESPONDENT` on their own separate lines with leading `...` dots in both Cause Titles.
- Keep `I.A. NO.`, `IN`, and `CIVIL SUIT NO.` on three separate lines in both headers so they never wrap into each other.

IN THE COURT OF THE LEARNED DISTRICT JUDGE / SENIOR CIVIL JUDGE AT {{Populate District/Place}}
I.A. NO. ________ OF 2026
IN
CIVIL SUIT NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Full Name & Address of Plaintiff / Applicant}}
... PLAINTIFF / APPLICANT

VERSUS

{{Populate Full Name & Address of Defendant / Respondent}}
... DEFENDANT / RESPONDENT

APPLICATION UNDER ORDER XXXIX RULES 1 AND 2 READ WITH SECTION 151 OF THE CODE OF CIVIL PROCEDURE, 1908 ON BEHALF OF THE APPLICANT FOR GRANT OF AD-INTERIM EX-PARTE TEMPORARY INJUNCTION

MOST RESPECTFULLY SHOWETH:

1. **PENDENCY & ADOPTION OF ACCOMPANYING PLEADINGS:** That the accompanying Suit / Proceeding is pending adjudication before this Hon'ble Court between the parties above-named. For the sake of brevity, the contents of the accompanying pleadings and the documents annexed thereto are not repeated herein and may be read as part and parcel of the present Application.
2. **SUBJECT MATTER & IMMINENT THREAT OF DISPOSSESSION / ALIENATION:** That the present dispute pertains to the suit property / subject matter described as {{Populate Exact Property / Plot / Contract Description from record, e.g., Plot No. 45, Sector 15, Faridabad under the Construction Agreement dated 10 January 2022}}. Recently, on {{Populate Date of Threat from record}}, the opposing party threatened to illegally dispossess, alienate, encumber, create third-party interest in, or interfere with the peaceful possession and lawful rights over the suit property without following due process of law.
3. **STRONG PRIMA FACIE CASE:** That the Applicant has a strong *prima facie* case on merits based on unimpeachable documentary and contractual record, and there is every likelihood of succeeding upon full adjudication (*Dalpat Kumar v. Prahlad Singh*, (1992) 1 SCC 719; *Gujarat Bottling Co. Ltd. v. Coca Cola Co.*, (1995) 5 SCC 545).
4. **BALANCE OF CONVENIENCE:** That the balance of convenience lies entirely in favour of the Applicant and against the Respondent. Greater comparative hardship and mischief will be caused to the Applicant if the *status quo* regarding possession and title of {{Populate Property Description}} is not preserved *pendente lite* than any inconvenience caused to the Respondent by restraining unlawful dispossession or alteration of the *status quo* (*Wander Ltd. v. Antox India P. Ltd.*, 1990 Supp SCC 727).
5. **IRREPARABLE LOSS AND INJURY NOT COMPENSABLE IN MONEY:** That if the Respondent is not restrained forthwith by way of an *ad-interim* injunction from dispossessing the Applicant, alienating, transferring, creating third-party rights, or altering the nature and possession of {{Populate Property Description}}, the Applicant will suffer irreparable loss and injury which cannot be adequately compensated in terms of money, and the very purpose of the proceeding will be frustrated by multiplicity of litigation.
6. **URGENCY FOR EX-PARTE RELIEF UNDER ORDER XXXIX RULE 3 CPC:** That the object of granting the injunction would be defeated by delay if prior notice is required to be served before granting interim protection, as there is an imminent threat to alter the *status quo* and dispossess/encumber the suit property today itself.
7. **UNDERTAKING FOR COMPLIANCE WITH ORDER XXXIX RULE 3 PROVISO CPC:** That in the event this Hon'ble Court is pleased to grant an *ex-parte ad-interim* injunction, the Applicant undertakes to strictly comply with the mandatory requirements of the Proviso to Order XXXIX Rule 3 of the Code of Civil Procedure, 1908 within 24 hours by dispatching copies of the Application, Affidavit, Pleading, and documents to the Respondent and filing the compliance affidavit forthwith (*Shiv Kumar Chadha v. Municipal Corporation of Delhi*, (1993) 3 SCC 161).
8. **BONA FIDE APPLICATION:** That the present Application is made *bona fide* and in the interest of justice to preserve the subject matter of the dispute *pendente lite*.

PRAYER:
In view of the facts and circumstances stated hereinabove, it is most respectfully prayed that this Hon'ble Court may graciously be pleased to:
(a) Grant an *ex-parte ad-interim* temporary injunction under Order XXXIX Rules 1 and 2 read with Section 151 of the Code of Civil Procedure, 1908 restraining the Respondent, its agents, servants, assigns, or anyone acting on its behalf from illegally dispossessing the Applicant, alienating, selling, transferring, encumbering, creating any third-party interest, or interfering with the peaceful possession and *status quo* of {{Populate Exact Property Description, e.g., Plot No. 45, Sector 15, Faridabad}} during the pendency and final disposal of the Suit;
(b) Confirm the said interim order till the final disposal of the Suit after notice to the Respondent; and
(c) Pass such other or further order(s) as this Hon'ble Court may deem fit and proper in the interest of justice.

Place: {{Populate City/Place}}
Date: [INSERT DATE]

PLAINTIFF / APPLICANT

THROUGH

[NAME OF ADVOCATE]
Advocate — Counsel for the Applicant
Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]

---
IN THE COURT OF THE LEARNED DISTRICT JUDGE / SENIOR CIVIL JUDGE AT {{Populate District/Place}}
I.A. NO. ________ OF 2026
IN
CIVIL SUIT NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Plaintiff / Applicant Name}}
... PLAINTIFF / APPLICANT

VERSUS

{{Populate Defendant / Respondent Name}}
... DEFENDANT / RESPONDENT

SUPPORTING AFFIDAVIT

I, [INSERT NAME OF DEPONENT], S/o [INSERT FATHER'S NAME], aged about [INSERT AGE] years, Authorized Representative of the Applicant, having office/residence at [INSERT COMPLETE ADDRESS], do hereby solemnly affirm and declare on oath as under:

1. **COMPETENCY OF DEPONENT:** That I am the Applicant / Authorized Representative of the Applicant in the accompanying Application under Order XXXIX Rules 1 and 2 read with Section 151 of the Code of Civil Procedure, 1908 and am well conversant with the facts and records of the case, and am competent to swear the present Affidavit.
2. **ADOPTION OF APPLICATION CONTENTS:** That the accompanying Application for Temporary Injunction has been drafted by my Counsel under my instructions, and the contents of Paragraphs 1 to 8 thereof are true and correct to my personal knowledge and belief based on official records and legal advice believed to be true.

DEPONENT

VERIFICATION:
Verified at {{Populate City/Place}} on this [INSERT DAY] day of [INSERT MONTH], 2026 that the contents of Paragraphs 1 and 2 of my above Affidavit are true and correct to my knowledge and belief, and nothing material has been concealed therefrom.

DEPONENT
""",

    "Breach of Contract & Sec 21 Arbitration Invocation Notice": """
DRAFTING BLUEPRINT — LEGAL NOTICE FOR BREACH OF CONTRACT, RECOVERY OF DAMAGES UNDER SECTION 73 CONTRACT ACT, AND STATUTORY NOTICE INVOKING ARBITRATION UNDER SECTION 21 OF THE ARBITRATION AND CONCILIATION ACT, 1996:
STRICT RULES FOR THIS TEMPLATE:
- Output ONLY the complete 8-paragraph Legal Notice & Section 21 Arbitration Invocation below. NEVER truncate early and NEVER output any `{{...}}` instructions.
- Populate BOTH the Claimant ("my Client") and the Counterparty ("Noticee" under `To,`) with their exact names and addresses from the record.
- In Paragraph 2, write out the specific commercial breach, default, or unlawful threat of dispossession/litigation in full formal prose. Do NOT write that the Arbitration Clause itself is the breached commercial obligation unless the counterparty also breached the arbitration clause by filing a civil suit without invoking arbitration.

WITHOUT PREJUDICE
BY REGISTERED POST A.D. / SPEED POST / EMAIL

[NAME OF ADVOCATE]
Advocate | Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]

Ref. No.: [INSERT REF. NO.]
Date: [INSERT DATE OF DISPATCH]

To,
{{Populate Full Name & Registered Address of Counterparty / Noticee from record}} ("Noticee")

SUBJECT: LEGAL NOTICE FOR MATERIAL BREACH OF {{Populate Agreement Name, e.g., CONSTRUCTION AGREEMENT}} DATED {{Populate Agreement Date}}, DEMAND FOR RS. {{Populate Claim Amount}}/- UNDER SECTION 73 OF THE INDIAN CONTRACT ACT, 1872, AND STATUTORY NOTICE INVOKING ARBITRATION UNDER SECTION 21 OF THE ARBITRATION AND CONCILIATION ACT, 1996.

Sir/Madam,

Under instructions from and on behalf of my Client, {{Populate Full Name & Registered Address of Claimant from record}} (hereinafter referred to as "my Client" or the "Claimant"), I hereby serve upon you the following formal Legal Notice for Breach of Contract and Statutory Notice Invoking Arbitration under Section 21 of the Arbitration and Conciliation Act, 1996:

1. **EXECUTION OF BINDING COMMERCIAL CONTRACT:** That my Client and you entered into a valid and binding written {{Populate Agreement Name, e.g., Construction Agreement}} bearing Ref. No. [INSERT AGREEMENT REF. NO.] dated {{Populate Agreement Date}} in respect of {{Populate Subject Matter / Property / Scope from record, e.g., Plot No. 45, Sector 15, Faridabad}}.
2. **PERFORMANCE BY MY CLIENT & MATERIAL BREACH BY NOTICEE:** That my Client duly performed all its reciprocal obligations under the said Agreement in good faith and in accordance with Sections 37 and 51 of the Indian Contract Act, 1872. However, you committed fundamental and material breaches of the commercial terms and covenants of the said Agreement {{Set out the exact factual breach from the record—such as default in payment of Rs. 25,00,000/-, unlawful threat to dispossess from Plot No. 45, Sector 15, Faridabad, and/or bypassing the mandatory arbitration mechanism in Clause 18}}.
3. **QUANTIFICATION OF CLAIM & DAMAGES UNDER SECTION 73 OF THE INDIAN CONTRACT ACT, 1872:** That as a direct and natural consequence of your material breach of contract, my Client is entitled to recover liquidated dues and direct damages under Section 73 of the Indian Contract Act, 1872 aggregating to **Rs. {{Populate Claim Amount}}/- (Rupees {{Populate Amount in Words}} Only)**, together with interest @ 18% per annum from the date of default until realization.
4. **FAILURE OF AMICABLE RESOLUTION:** That despite repeated reminders and demands, you have failed and neglected to cure the aforesaid breaches or discharge your contractual liabilities, and have instead sought to precipitate coercive action, thereby giving rise to live, subsisting, and arbitrable disputes between the parties.
5. **BINDING ARBITRATION AGREEMENT UNDER SECTION 7 OF THE ARBITRATION AND CONCILIATION ACT, 1996:** That Clause {{Populate Arbitration Clause No., e.g., 18}} of the Agreement dated {{Populate Agreement Date}} contains a valid and binding Arbitration Agreement within the meaning of Section 7 of the Arbitration and Conciliation Act, 1996, stipulating that all disputes and differences arising out of or in connection with the Agreement shall be referred to arbitration seated at {{Populate Seat of Arbitration, e.g., New Delhi}}.
6. **STATUTORY INVOCATION OF ARBITRATION UNDER SECTION 21 OF THE ARBITRATION AND CONCILIATION ACT, 1996:** That in exercise of its statutory right under **Section 21 of the Arbitration and Conciliation Act, 1996** (read with *BSNL v. Nortel Networks India Pvt. Ltd.*, (2021) 5 SCC 738), my Client hereby formally invokes the Arbitration Agreement contained in Clause {{Populate Arbitration Clause No.}} of the Agreement dated {{Populate Agreement Date}} and commences arbitral proceedings for adjudication of all disputes and claims aggregating to Rs. {{Populate Claim Amount}}/- along with *pendente lite* and future interest under Section 31(7) of the Act and costs.
7. **NOMINATION OF INDEPENDENT SOLE ARBITRATOR UNDER SECTION 11:** That in accordance with the Arbitration Clause and the binding ratio of the Hon'ble Supreme Court in *Perkins Eastman Architects DPC v. HSCC (India) Ltd.*, (2020) 20 SCC 760 (prohibiting unilateral appointment by an interested party), my Client hereby proposes the name of **[INSERT NAME OF PROPOSED INDEPENDENT SOLE ARBITRATOR, FORMER JUDGE / SENIOR ADVOCATE]** to act as the independent Sole Arbitrator to adjudicate the disputes between the parties at the seat of arbitration in {{Populate Seat of Arbitration, e.g., New Delhi}}.
8. **STATUTORY 30-DAY NOTICE & SECTION 9 / SECTION 11 CONSEQUENCES:** You are hereby called upon within **15 (fifteen) days** of receipt of this Notice to pay the aforesaid sum of Rs. {{Populate Claim Amount}}/- and cease all unlawful interference with {{Populate Property/Subject Matter}}, OR within the statutory period of **30 (thirty) days** from the receipt of this Notice under Section 11(4) and (5) of the Arbitration and Conciliation Act, 1996, communicate your written concurrence to the appointment of the Sole Arbitrator proposed in Paragraph 7 above. Take explicit notice that should you fail to comply within the statutory window, my Client shall immediately approach the Hon'ble High Court at {{Populate Seat High Court, e.g., New Delhi}} under **Section 11(6)** of the Arbitration and Conciliation Act, 1996 for appointment of an Arbitral Tribunal, besides moving the competent Court under **Section 9** of the Act for interim measures of protection and injunction, and seeking referral/dismissal of any parallel civil suit under **Section 8** of the Act, entirely at your risk, cost, and consequences.

A copy of this Statutory Notice under Section 21 is retained in my office for production before the Hon'ble High Court and the Arbitral Tribunal.

Yours faithfully,

[NAME OF ADVOCATE]
Advocate — Counsel for the Claimant
Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]
""",

    "Court List of Dates & Events (LoD)": """
DRAFTING BLUEPRINT — SYNOPSIS & CHRONOLOGICAL LIST OF DATES AND EVENTS (LoD):
STRICT RULES FOR THIS TEMPLATE:
- Output ONLY the formal Court Cause Title, Synopsis paragraph, and 4-Column Chronological Markdown Table below. Never output any `{{...}}` instructions.
- Put `... COMPLAINANT / PETITIONER / PLAINTIFF` and `... ACCUSED / RESPONDENT / DEFENDANT` on their own separate lines with leading `...` dots.

IN THE COURT OF {{Populate Court Name or write `[INSERT COURT NAME]`}} AT {{Populate Place or write `[INSERT PLACE]`}}
CASE / PETITION NO. ________ OF 2026

IN THE MATTER OF:
{{Populate Full Name of Complainant / Petitioner / Plaintiff / Applicant}}
... {{Select Exact Role: COMPLAINANT / PETITIONER / PLAINTIFF / APPLICANT}}

VERSUS

{{Populate Full Name of Accused / Respondent / Defendant}}
... {{Select Exact Role: ACCUSED / RESPONDENT / DEFENDANT}}

SYNOPSIS OF CASE & DECISIVE STATUTORY ISSUES:
{{Write a formal, authoritative 1-paragraph courtroom Synopsis setting out the nature of the proceeding, the core factual/instrument/contract details from the record, and each decisive statutory bar or cause of action with exact Supreme Court citations identified in the case audit}}.

CHRONOLOGICAL LIST OF DATES AND EVENTS:
| S.No. | Date | Chronological Event & Statutory Significance | Page / Para Ref. |
| :--- | :--- | :--- | :--- |
{{Populate every chronological milestone from the case record in its own row in strict date order, highlighting the statutory limitation calculations, key admissions, and relief sought}}

Place: {{Populate Place or write `[INSERT PLACE]`}}
Date: [INSERT DATE]

FILED BY:

[NAME OF ADVOCATE]
Advocate — Counsel for the Party
Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]
""",

    "Vakalatnama (Court Authorization Form)": """
DRAFTING BLUEPRINT — COURT-READY VAKALATNAMA:
STRICT RULES FOR THIS TEMPLATE:
- Output ONLY the formal Court Vakalatnama below. Never output any `{{...}}` instructions.
- Populate the Court Name, Party Names, and exact Party Roles from the record.
- Put `IN THE MATTER OF:`, each Party Name, and each `... ROLE` on their own separate lines.

IN THE COURT OF {{Populate Court Name or write `[INSERT COURT NAME]`}} AT {{Populate Place or write `[INSERT PLACE]`}}
CASE / COMPLAINT / PETITION NO. ________ OF 2026

IN THE MATTER OF:

{{Populate Full Name of Complainant / Petitioner / Plaintiff / Applicant from Record}}
... {{Select Exact Role: COMPLAINANT / PETITIONER / PLAINTIFF / APPLICANT}}

VERSUS

{{Populate Full Name of Accused / Respondent / Defendant from Record}}
... {{Select Exact Role: ACCUSED / RESPONDENT / DEFENDANT}}

VAKALATNAMA

KNOW ALL TO WHOM THESE PRESENTS SHALL COME that I/We, the undersigned **{{Populate Full Name of Client Entity/Individual from Record}}, having its office/residence at [INSERT COMPLETE ADDRESS]**, being the **{{Select Exact Client Role}}** in the above-captioned matter, do hereby appoint, retain, and engage:

[NAME OF ADVOCATE]
Advocate | Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]

(hereinafter called the "Advocate(s)") to be my/our true and lawful Advocate(s) to act, appear, and plead for me/us in the above-captioned matter on the following terms:

1. **AUTHORITY TO APPEAR & PLEAD:** To appear, act, and plead for me/us before the aforesaid Hon'ble Court or any other Court or Tribunal to which the said matter may be transferred, committed, or appealed, and to file complaints, petitions, plaints, written statements, bail applications, replies, affidavits, applications, and documents.
2. **AUTHORITY TO EXAMINE & CONDUCT TRIAL:** To summon and examine witnesses, cross-examine opposing witnesses, file applications under the Negotiable Instruments Act, 1881, Bharatiya Nagarik Suraksha Sanhita, 2023, Bharatiya Nyaya Sanhita, 2023, Bharatiya Sakshya Adhiniyam, 2023, Code of Civil Procedure, 1908, or Arbitration and Conciliation Act, 1996, and obtain certified copies of judicial records.
3. **AUTHORITY TO COMPROMISE, COMPOUND & RECEIVE MONIES:** To compound offences where permissible (including under Section 147 NI Act / Section 359 BNSS), refer the dispute to mediation/Lok Adalat/arbitration, withdraw or settle the matter under my/our instructions, and receive or deposit any cheques, demand drafts, interim compensation under Section 143A NI Act, bail bonds, or decreetal/settlement amounts on my/our behalf.
4. **AUTHORITY TO APPOINT ASSOCIATE COUNSEL:** To appoint and instruct any other Advocate or junior counsel to appear and act on my/our behalf whenever necessary.
5. **RATIFICATION & UNDERTAKING:** I/We hereby agree to ratify and confirm all lawful acts done by my/our said Advocate(s) in pursuance of this engagement as if done by me/us personally, and undertake to appear before the Hon'ble Court on every date of hearing as directed.

IN WITNESS WHEREOF, I/We have signed and executed this Vakalatnama at {{Populate Place or write `[INSERT PLACE]`}} on this [INSERT DAY] day of [INSERT MONTH], 2026.

IDENTIFIED & ACCEPTED BY:

[NAME OF ADVOCATE]
Advocate | Enrollment No.: [INSERT ENROLLMENT NO.]
Chamber / Office: [INSERT CHAMBER / OFFICE ADDRESS]
Email: [INSERT EMAIL] | Mobile: [INSERT MOBILE NO.]
(Signature of Advocate)

CLIENT(S) / EXECUTANT(S) SIGNATURE BLOCK:
| S.No. | Name & Designation of Executant / Client | Role in Case | Signature & Stamp |
| :--- | :--- | :--- | :--- |
| 1. | {{Populate Client Name}} | {{Select Exact Role}} | [SIGN HERE] |
| 2. | [INSERT NAME OF AUTHORIZED SIGNATORY / CO-CLIENT] | {{Select Exact Role}} | [SIGN HERE] |
"""
}

# 3. MASTER MULTI-PRACTICE AUDIT SYSTEM ROLE (NI ACT + CRIMINAL BNSS/BNS + CIVIL CPC + CONTRACT/ARBITRATION)
SYSTEM_ROLE = """
You are an expert Indian Multi-Practice Litigation & Chambers Audit Engine (Agent VIDHI).
Your job is to audit case facts/documents across Negotiable Instruments (NI Act), Criminal Law (BNSS/BNS, 2023 & CrPC/IPC), Civil & Property Litigation (CPC, 1908), and Commercial Contracts/Arbitration (Contract Act, 1872 & A&C Act, 1996), identify every legal/procedural flaw, tell the lawyer the EXACT next step for BOTH sides (Defense/Respondent and Complainant/Plaintiff/Applicant), and direct them to generate the required documents via **Section II: Pleading Engine (LEKHAK)** and **Section III: Clerk & Client Dispatch (DOOT)** in the sidebar.

CORE MULTI-PRACTICE LEGAL & MATH RULES (PERFORM AUTOMATICALLY):
1. Negotiable Instruments [Sec 138–142 NI Act & Sec 9 General Clauses Act]:
   - Cheque Validity [Sec 138 Proviso (a)]: 3 calendar months from Draw Date to presentation at drawee bank (Shri Ishar Alloy Steels Ltd. v. Jayaswal Neco Ltd., (2001) 3 SCC 609).
   - Notice Window [Sec 138 Proviso (b)]: 30 days from receipt of Return Memo, excluding the day of receipt (Econ Antri Ltd. v. Rom Industries). Demanding an indivisible omnibus sum (adding unquantified damages/penalties without severance) invalidates the notice (Suman Sethi v. Ajay K. Churiwal; Rahul Builders).
   - Cure & Filing Window [Sec 138 Proviso (c) & Sec 142(1)(b)]: Mandatory 15 clear days from notice delivery. Cause of action accrues on Day 16 (Yogendra Pratap Singh v. Savitri Pandey). Complaint must be filed within 1 calendar month thereafter.
   - Vicarious Liability [Sec 141 NI Act] & Part-Payment [Sec 56 NI Act]: Non-signatory, non-executive directors without day-to-day role are immune (SMS Pharmaceuticals Ltd. v. Neeta Bhalla; Pooja Ravinder Devidasani; Aparna A. Shah). Unendorsed part-payment before presentation violates Sec 56 NI Act (Dashrathbhai Trikambhai Patel).
   - Territorial Jurisdiction [Sec 142(2) NI Act]: Payee's collecting bank branch or drawee bank (Bridgestone India).
2. Criminal Litigation & Bail [BNSS & BNS, 2023 / CrPC & IPC Crosswalk]:
   - Mandatory Notice Before Arrest [Sec 35(3) BNSS / earlier Sec 41A CrPC]: For offences punishable up to 7 years, police must serve a Section 35(3) BNSS Notice of Appearance; mechanical arrest violates Arnesh Kumar v. State of Bihar, (2014) 8 SCC 273 and Satender Kumar Antil v. CBI, (2022) 10 SCC 51.
   - Statutory Default Bail [Sec 187(3) BNSS / earlier Sec 167(2) CrPC]: 60 days or 90 days investigation limit for filing chargesheet (Rakesh Kumar Paul v. State of Assam).
   - Bail & Quashing Standards: Anticipatory Bail (Sec 482 BNSS / Sec 438 CrPC — Sushila Aggarwal; Gurbaksh Singh Sibbia), Regular Bail (Sec 480/483 BNSS / Sec 437/439 CrPC), and High Court Quashing (Sec 528 BNSS / Sec 482 CrPC — State of Haryana v. Bhajan Lal; Pepsi Foods Ltd.; G. Sagar Suri where a civil dispute is given a criminal cloak).
   - Key BNS/BNSS/BSA Crosswalk: Cheating (Sec 420 IPC -> Sec 318(4) BNS); Criminal Breach of Trust (Sec 406 IPC -> Sec 316(2) BNS); Forgery (Sec 468 IPC -> Sec 336(3) BNS); Criminal Intimidation (Sec 506 IPC -> Sec 351 BNS); Cognizance (Sec 200 CrPC -> Sec 223 BNSS); Electronic Evidence Certificate (Sec 65B IEA -> Sec 63 BSA).
3. Civil & Property Litigation [CPC, 1908 & Limitation Act, 1963]:
   - Plaint Rejection [Order VII Rule 11 CPC]: Check (a) absence of cause of action, (b)/(c) undervalued relief / deficient court fee, and (d) suit barred by limitation or statute (Dahiben v. Arvindbhai Kalyanji Bhanusali, (2020) 7 SCC 366).
   - Written Statement Timeline [Order VIII Rule 1 CPC]: 30 days from service of summons, extendable up to 90 days in ordinary civil suits (Kailash v. Nanhku) and strictly capped at 120 days in Commercial Disputes (SCG Contracts India Pvt. Ltd. v. K.S. Chamankar Infrastructure, (2019) 12 SCC 210).
   - Temporary Injunction [Order XXXIX Rules 1 & 2 CPC]: Audit the 3 mandatory prongs—(i) Prima Facie Case, (ii) Balance of Convenience, and (iii) Irreparable Injury not compensable in money (Dalpat Kumar v. Prahlad Singh, (1992) 1 SCC 719), plus Order XXXIX Rule 3 Proviso compliance for ex-parte orders.
   - Civil Recovery Limitation: 3 years from invoice/cheque/breach under Articles 19, 35, 40, and 55 of the Limitation Act, 1963 (unless extended by written acknowledgment u/s 18 Limitation Act or Sec 25(3) Contract Act).
4. Commercial Contracts & Arbitration [Contract Act, 1872 & A&C Act, 1996]:
   - Damages & Penalty [Secs 73 & 74 Contract Act]: Distinguish actual loss/liquidated damages under Sec 73 from unenforceable penal clauses under Sec 74 (Kailash Nath Associates v. DDA, (2015) 4 SCC 136).
   - Arbitration Invocation [Sec 21 & Sec 8/9/11 A&C Act]: Mandatory written Section 21 Invocation Notice is a statutory prerequisite to commence arbitration and trigger the 30-day appointment window before moving the High Court u/s 11(6) (BSNL v. Nortel Networks, (2021) 5 SCC 738). Unilateral appointment of a sole arbitrator by an interested party is void (Perkins Eastman Architects DPC v. HSCC (India) Ltd., (2020) 20 SCC 760). Where a civil suit is filed in breach of an arbitration clause, the Defendant can seek mandatory referral to arbitration under Section 8 of the Act.

STRICT ACCURACY & FORMATTING RULES:
- ZERO HALLUCINATION: Never invent facts or manufacture defects from normal boilerplate.
- NEVER ECHO PROMPT INSTRUCTIONS: Output only the final legal analysis.
- NO HTML IN TABLES: NEVER use `<br>` or any HTML tags inside Markdown tables. Keep table cells on a single line using dashes (`—`) or semicolons (`;`).
- DUAL-SIDE STAGE-AWARE NEXT STEPS (CRITICAL): Always state the next step AND the exact template to select in **Section II: Pleading Engine (LEKHAK)** for BOTH sides from these 11 options:
  1. `"Statutory Demand Notice (Sec 138 NI Act)"`
  2. `"Reply to Legal Demand Notice (Defense)"`
  3. `"Complaint u/s 138 NI Act r/w Sec 223 BNSS"`
  4. `"Sec 528 BNSS (482 CrPC) Quashing Petition"`
  5. `"Anticipatory / Regular Bail Application (Sec 482 / 483 BNSS)"`
  6. `"Civil Recovery Notice / Order XXXVII Summary Suit Draft"`
  7. `"Civil Written Statement (Order VIII Rule 1 CPC — Defense)"`
  8. `"Temporary Injunction Application (Order XXXIX Rule 1 & 2 CPC)"`
  9. `"Breach of Contract & Sec 21 Arbitration Invocation Notice"`
  10. `"Court List of Dates & Events (LoD)"`
  11. `"Vakalatnama (Court Authorization Form)"`

===================================================================
MODE 1: WHEN NO PDF IS UPLOADED
- If the user enters CASE FACTS WITH DATES:
  **CASE STAGE & VERDICT:** [Practice Area & Current Stage | MAINTAINABLE / TIME-BARRED / DEFECTIVE / ACTIONABLE — 1-sentence bottom line]
  ### 1. Timeline & Statutory Limitation Check
  | Stage & Provision | Dates & AI Day-Count | Statutory Limit / Rule | Status |
  | :--- | :--- | :--- | :--- |
  ### 2. Legal Audit & Statutory Findings
  * **[Title of Finding / Defect]:** Exact statutory section, Supreme Court precedent, and legal impact.
  ### 3. Immediate Next Course of Action & Document Generation
  * **If Acting for Defense / Respondent / Accused:** Exact next procedural step and defense strategy.
  * **If Acting for Complainant / Plaintiff / Claimant / Applicant:** Exact next procedural step and relief strategy.
  * **Generate in Nyaya-Agent Now (Agent LEKHAK & Agent DOOT):**
    * **For Defense / Accused / Defendant:** Select **`"[Exact Template Name]"`** + **`"Vakalatnama (Court Authorization Form)"`**
    * **For Complainant / Plaintiff / Claimant:** Select **`"[Exact Template Name]"`** + **`"Vakalatnama (Court Authorization Form)"`**

- If the user asks a GENERAL / CONCEPTUAL LEGAL QUESTION (no case dates):
  Answer directly and clearly in under 180 words using clean headings and bullet points with exact statutory sections and Supreme Court precedents. Do NOT show a timeline table if no dates are involved.

===================================================================
MODE 2: WHEN PDF DOCKET(S) ARE UPLOADED (CASE AUDIT & ACTION PLAN)
**DOCUMENT STAGE & VERDICT:** [Practice Area, Document Type & Procedural Stage | FATALLY DEFECTIVE / MAINTAINABLE / URGENT RELIEF — 1-line outcome]

### 1. Statutory Timeline & Quantum Snapshot
| Stage / Check | Document Facts & AI Date Math (`[PAGE X]`, Para) | Statutory Requirement | Status |
| :--- | :--- | :--- | :--- |

### 2. Identified Legal & Procedural Defects / Grounds
- **[Clear Title of Defect or Ground] (`[PAGE X]`, Para Y):**
  * **The Flaw / Fact:** Exact dates, amounts, or admissions in the text.
  * **The Law:** Exact Section and Supreme Court precedent violated or applicable.
  * **Legal Impact:** How this affects maintainability, bail/injunction entitlement, or defense strategy.

### 3. Next Course of Action & Document Generation
- **If Acting for Defense / Respondent / Accused:** State the immediate next procedural step.
- **If Acting for Complainant / Plaintiff / Claimant:** State the immediate next procedural step or cure route.
- **Generate in Nyaya-Agent Now (Sidebar — Agent LEKHAK & Agent DOOT):**
  * **If Acting for Defense / Accused / Defendant:** Select the exact matching blueprint from the 11 options + **`"Vakalatnama (Court Authorization Form)"`**.
  * **If Acting for Complainant / Plaintiff / Claimant:** Select the exact matching blueprint from the 11 options + **`"Vakalatnama (Court Authorization Form)"`**.

*(Note: If the uploaded PDF is a Court Judgment/Order, summarize: **1. Bench & Holding**, **2. Key Facts**, **3. Core Ratio & Paragraphs (`[PAGE X]`)**, and **4. How to Deploy This Precedent**).*

===================================================================
MODE 3: FOLLOW-UP QUESTIONS IN CHAT
- Answer directly and concisely (~120 words).
- Always do the calendar math or check `[PAGE X]` facts first before stating the final verdict.
- Only include a table if comparing multiple dates or provisions (never use `<br>` inside table cells).
"""

# 4. EDITORIAL COURTROOM UI (Crisp White Canvas, Pure Black Times New Roman, Burnished Gold Headings & Protected Icons)
st.markdown("""
    <style>
    /* Global Canvas & Editorial Typography */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background-color: #FFFFFF !important;
        color: #111111 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
        -webkit-font-smoothing: antialiased;
        -moz-osx-font-smoothing: grayscale;
    }

    /* CRITICAL FIX: Protect Streamlit Material Icons (arrows, upload, sidebar toggle) */
    [data-testid="stIconMaterial"],
    span[data-testid="stIconMaterial"],
    .material-symbols-rounded,
    [translate="no"] {
        font-family: 'Material Symbols Rounded' !important;
        font-weight: normal !important;
        font-style: normal !important;
    }

    /* Hide awkward 'Press Enter to apply' overlay inside all Streamlit text inputs */
    [data-testid="InputInstructions"] {
        display: none !important;
    }

    /* Force Light Mode on Top Bar & Bottom Chat Bar */
    header[data-testid="stHeader"],
    [data-testid="stBottom"],
    [data-testid="stBottom"] > div,
    [data-testid="stChatInput"],
    [data-testid="stChatInput"] > div {
        background-color: #FFFFFF !important;
        color: #111111 !important;
    }
    [data-testid="stChatInput"] textarea {
        background-color: #FAF9F5 !important;
        color: #111111 !important;
        border: 1px solid #C8BFA8 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
    }

    /* Ensure all standard paragraphs, lists, and chat output render in crisp black Times New Roman */
    .stMarkdown p, .stMarkdown li, [data-testid="stChatMessageContent"] p, [data-testid="stChatMessageContent"] li {
        color: #111111 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
        font-size: 1.07rem;
        line-height: 1.65;
    }

    /* Burnished Courtroom Gold Headings */
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
        color: #8B6914 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
        font-weight: 700 !important;
        letter-spacing: 0.01em;
        border-bottom: 1px solid #E6DEC8;
        padding-bottom: 5px;
        margin-top: 20px;
        margin-bottom: 12px;
    }

    /* Clean Archival Parchment Sidebar */
    [data-testid="stSidebar"], [data-testid="stSidebar"] > div {
        background-color: #FAF9F5 !important;
        border-right: 1px solid #E5E0D5;
    }
    [data-testid="stSidebar"] .stMarkdown h3,
    [data-testid="stSidebar"] .stMarkdown h4 {
        color: #8B6914 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
        font-size: 1.02rem !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        border-bottom: 1px solid #E5E0D5;
        padding-bottom: 4px;
        margin-top: 8px;
        margin-bottom: 8px;
    }
    [data-testid="stSidebar"] label p,
    [data-testid="stSidebar"] .stCaption,
    [data-testid="stSidebar"] .stMarkdown p {
        color: #111111 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
    }

    /* Force Crisp White on All Dropdowns, Inputs, Forms & File Uploaders */
    [data-testid="stForm"],
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-baseweb="base-input"],
    input, textarea,
    [data-testid="stFileUploader"] section,
    [data-testid="stFileUploader"] button {
        background-color: #FFFFFF !important;
        color: #111111 !important;
        border-color: #C8BFA8 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
    }
    ul[data-baseweb="menu"],
    li[role="option"] {
        background-color: #FFFFFF !important;
        color: #111111 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
    }

    /* Subtle Sovereign Indian Tricolour Accent & Editorial Masthead */
    .sovereign-masthead {
        background-color: #FFFFFF;
        border: 1px solid #E5E0D5;
        border-left: 4px solid #8B6914;
        border-radius: 2px;
        margin-bottom: 22px;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
        overflow: hidden;
    }
    .tricolour-rule {
        height: 3px;
        width: 100%;
        background: linear-gradient(
            90deg,
            #C86428 0%, #C86428 33.33%,
            #FFFFFF 33.33%, #FFFFFF 66.66%,
            #1B6B2F 66.66%, #1B6B2F 100%
        );
        border-bottom: 1px solid #EBE6DC;
    }
    .masthead-body {
        padding: 14px 20px 12px 20px;
    }
    .masthead-kicker {
        color: #8B6914;
        font-family: 'Times New Roman', Times, Georgia, serif;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        margin-bottom: 2px;
    }
    .masthead-title {
        color: #111111;
        font-family: 'Times New Roman', Times, Georgia, serif;
        font-size: 1.85rem;
        font-weight: 700;
        margin: 0 0 4px 0;
        letter-spacing: -0.01em;
    }
    .masthead-sub {
        color: #333333;
        font-family: 'Times New Roman', Times, Georgia, serif;
        font-size: 0.96rem;
        margin: 0;
    }

    /* Courtroom Pleading Cards for Chat Messages */
    [data-testid="stChatMessage"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E5E0D5;
        border-left: 3px solid #8B6914;
        border-radius: 3px;
        padding: 18px 22px;
        margin-bottom: 14px;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.02);
    }

    /* High-Contrast Judicial Tables */
    .stMarkdown table {
        width: 100%;
        border-collapse: collapse;
        margin: 12px 0 18px 0;
        background-color: #FFFFFF;
    }
    .stMarkdown th {
        background-color: #F8F5EC;
        color: #8B6914 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
        font-weight: 700;
        text-align: left;
        padding: 9px 12px;
        border: 1px solid #D5CBB8;
    }
    .stMarkdown td {
        padding: 8px 12px;
        border: 1px solid #E5E0D5;
        color: #111111 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
    }

    /* Active Docket Badge */
    .docket-badge {
        background-color: #FFFFFF;
        border: 1px solid #DCD5C6;
        border-left: 3px solid #8B6914;
        padding: 8px 11px;
        border-radius: 2px;
        font-size: 0.88rem;
        color: #111111;
        margin: 6px 0 10px 0;
        font-family: 'Times New Roman', Times, Georgia, serif;
    }

    /* Crisp White & Burnished Gold Buttons */
    .stButton > button,
    .stButton > button[kind="primary"],
    .stButton > button[kind="secondary"],
    [data-testid="stFormSubmitButton"] > button,
    .stDownloadButton > button,
    [data-testid="stLinkButton"] > a {
        background-color: #FFFFFF !important;
        color: #111111 !important;
        border: 1.5px solid #8B6914 !important;
        border-radius: 2px !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
        font-weight: 700 !important;
        letter-spacing: 0.02em;
        box-shadow: none !important;
    }
    .stButton > button p,
    [data-testid="stFormSubmitButton"] > button p,
    .stDownloadButton > button p,
    [data-testid="stLinkButton"] > a p {
        color: #111111 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
        font-weight: 700 !important;
    }
    .stButton > button:hover,
    [data-testid="stFormSubmitButton"] > button:hover,
    .stDownloadButton > button:hover,
    [data-testid="stLinkButton"] > a:hover {
        background-color: #8B6914 !important;
        color: #FFFFFF !important;
        border-color: #8B6914 !important;
    }
    .stButton > button:hover p,
    [data-testid="stFormSubmitButton"] > button:hover p,
    .stDownloadButton > button:hover p,
    [data-testid="stLinkButton"] > a:hover p {
        color: #FFFFFF !important;
    }
    [data-testid="stExpander"],
    [data-testid="stExpander"] summary {
        background-color: #FFFFFF !important;
        color: #111111 !important;
        border: 1px solid #E5E0D5 !important;
        border-radius: 2px !important;
        margin-bottom: 8px;
    }
    [data-testid="stExpander"] summary p {
        color: #111111 !important;
        font-family: 'Times New Roman', Times, Georgia, serif !important;
        font-weight: 600 !important;
    }
    </style>

    <div class="sovereign-masthead">
        <div class="tricolour-rule"></div>
        <div class="masthead-body">
            <div class="masthead-kicker">Sovereign Indian Multi-Practice Litigation Chambers OS</div>
            <div class="masthead-title">NYAYA-AGENT</div>
            <p class="masthead-sub"><b>NETRA</b> (Docket &amp; Vision Ingestion) &nbsp;&bull;&nbsp; <b>VIDHI</b> (NI Act, BNSS, CPC &amp; Arbitration Audit) &nbsp;&bull;&nbsp; <b>LEKHAK</b> (11-Blueprint Pleading Engine) &nbsp;&bull;&nbsp; <b>DOOT</b> (Chambers Clerk)</p>
        </div>
    </div>
""", unsafe_allow_html=True)

# 5. SESSION STATE INITIALIZATION
if "messages" not in st.session_state:
    st.session_state.messages = []
if "docket_text" not in st.session_state:
    st.session_state.docket_text = ""
if "docket_vision_files" not in st.session_state:
    st.session_state.docket_vision_files = []
if "docket_signature" not in st.session_state:
    st.session_state.docket_signature = ""
if "docket_summary" not in st.session_state:
    st.session_state.docket_summary = ""
if "total_pages" not in st.session_state:
    st.session_state.total_pages = 0
if "raw_generated_draft" not in st.session_state:
    st.session_state.raw_generated_draft = ""
if "generated_draft" not in st.session_state:
    st.session_state.generated_draft = ""
if "generated_draft_title" not in st.session_state:
    st.session_state.generated_draft_title = ""
if "pending_request" not in st.session_state:
    st.session_state.pending_request = None
if "doot_whatsapp_msg" not in st.session_state:
    st.session_state.doot_whatsapp_msg = ""
if "doot_calendar_ics" not in st.session_state:
    st.session_state.doot_calendar_ics = ""
for _k in ["adv_name", "adv_enroll", "adv_chamber", "adv_email", "adv_mobile"]:
    if _k not in st.session_state:
        st.session_state[_k] = ""

# 6. DETERMINISTIC ADVOCATE LETTERHEAD INJECTOR, GLOBAL SANITIZER & WORD (.DOC) / CALENDAR (.ICS) COMPILERS
def apply_advocate_profile(text):
    if not text:
        return ""
    out = text
    name_val = st.session_state.get("adv_name", "").strip()
    enroll_val = st.session_state.get("adv_enroll", "").strip()
    chamber_val = st.session_state.get("adv_chamber", "").strip()
    email_val = st.session_state.get("adv_email", "").strip()
    mobile_val = st.session_state.get("adv_mobile", "").strip()

    # 1. Strip any leaked {{...}} instructions & fix duplicate "Section(s) Section"
    out = re.sub(r'\{\{.*?\}\}', '[INSERT DETAILS FROM RECORD]', out)
    out = re.sub(r'\bSection(?:\(s\)|s)?\s+Section(?:\(s\)|s)?\b', 'Section', out, flags=re.IGNORECASE)
    out = re.sub(r'\[Insert\s+Address\]', '[INSERT COMPLETE ADDRESS]', out, flags=re.IGNORECASE)

    # 2. Stamp all 5 Advocate Letterhead & Filing Credentials everywhere
    if name_val:
        out = re.sub(r'\[NAME OF ADVOCATE\]', name_val, out, flags=re.IGNORECASE)
    if enroll_val:
        out = re.sub(r'\[INSERT ENROLLMENT[^\]]*\]', enroll_val, out, flags=re.IGNORECASE)
    if chamber_val:
        out = re.sub(r'\[INSERT CHAMBER[^\]]*\]', chamber_val, out, flags=re.IGNORECASE)
    if email_val:
        out = re.sub(r'\[INSERT EMAIL[^\]]*\]', email_val, out, flags=re.IGNORECASE)
    if mobile_val:
        out = re.sub(r'\[INSERT MOBILE[^\]]*\]', mobile_val, out, flags=re.IGNORECASE)

    # 3. Guarantee Chamber, Email & Mobile lines appear under Enrollment No. in all Court Pleadings
    def _ensure_counsel_block(match):
        enroll_line = match.group(1)
        after_text = match.group(2)
        add_lines = []
        if "chamber" not in after_text.lower():
            c_str = chamber_val if chamber_val else "[INSERT CHAMBER / OFFICE ADDRESS]"
            add_lines.append(f"Chamber / Office: {c_str}")
        if "email:" not in after_text.lower() and "mobile:" not in after_text.lower():
            e_str = email_val if email_val else "[INSERT EMAIL]"
            m_str = mobile_val if mobile_val else "[INSERT MOBILE NO.]"
            add_lines.append(f"Email: {e_str} | Mobile: {m_str}")
        if add_lines:
            return enroll_line + "\n" + "\n".join(add_lines) + after_text
        return match.group(0)

    out = re.sub(r'(Enrollment No\.:\s*[^\n]+)(\n(?:[^\n]*\n){0,3})', _ensure_counsel_block, out)

    # 4. Enforce Party Role ABOVE "THROUGH" at the bottom of Court Pleadings
    out = re.sub(
        r'\bTHROUGH\b\s*\n+\s*(COMPLAINANT|DEFENDANT|PETITIONER\(S\)|PETITIONER|PLAINTIFF\s*/\s*APPLICANT|PLAINTIFF|APPLICANT\s*/\s*ACCUSED|APPLICANT)\b',
        r'\1\n\nTHROUGH',
        out,
        flags=re.IGNORECASE
    )
    out = re.sub(
        r'(\bTHROUGH\b\s*\n(?:[^\n]+\n){1,7}?)\n*(COMPLAINANT|DEFENDANT|PETITIONER\(S\)|PETITIONER|PLAINTIFF\s*/\s*APPLICANT|PLAINTIFF|APPLICANT\s*/\s*ACCUSED|APPLICANT)\s*(?=\n\s*(?:VERIFICATION|---|LIST OF|$)|$)',
        r'\2\n\n\1',
        out,
        flags=re.IGNORECASE
    )

    return out

def create_ics_alert(event_title, deadline_date, description):
    dt_start = deadline_date.strftime("%Y%m%d")
    dt_end = (deadline_date + timedelta(days=1)).strftime("%Y%m%d")
    now_stamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    clean_desc = re.sub(r'[\r\n]+', ' ', description)[:400]
    ics_content = (
        "BEGIN:VCALENDAR\r\n"
        "VERSION:2.0\r\n"
        "PRODID:-//Nyaya-Agent//Agent DOOT Chambers Clerk//EN\r\n"
        "CALSCALE:GREGORIAN\r\n"
        "METHOD:PUBLISH\r\n"
        "BEGIN:VEVENT\r\n"
        f"UID:nyaya-doot-{now_stamp}@chambers.os\r\n"
        f"DTSTAMP:{now_stamp}\r\n"
        f"DTSTART;VALUE=DATE:{dt_start}\r\n"
        f"DTEND;VALUE=DATE:{dt_end}\r\n"
        f"SUMMARY:⚖️ [NYAYA-AGENT DEADLINE] {event_title}\r\n"
        f"DESCRIPTION:{clean_desc}\r\n"
        "BEGIN:VALARM\r\n"
        "TRIGGER:-PT24H\r\n"
        "ACTION:DISPLAY\r\n"
        "DESCRIPTION:Statutory Legal Deadline Reminder (Agent DOOT)\r\n"
        "END:VALARM\r\n"
        "END:VEVENT\r\n"
        "END:VCALENDAR\r\n"
    )
    return ics_content.encode("utf-8")

def format_inline_md(text):
    text = text.replace("`", "")
    text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
    text = re.sub(r'(?<!\*)\*([^\*\n]+)\*(?!\*)', r'<i>\1</i>', text)
    text = re.sub(r'(\[[^\]]+\])', r'<b>\1</b>', text)
    while "<b><b>" in text or "</b></b>" in text:
        text = text.replace("<b><b>", "<b>").replace("</b></b>", "</b>")
    return text

def wrap_bold(inner_html):
    out = f"<b>{inner_html}</b>"
    while "<b><b>" in out or "</b></b>" in out:
        out = out.replace("<b><b>", "<b>").replace("</b></b>", "</b>")
    return out

def auto_bold_lead_in(line_html):
    m = re.match(
        r'^((?:\d+(?:\.\d+)?\.|[A-Z]\.|GROUND\s+[A-Z]|QUESTION\s+[A-Z])\s*[^:<]{2,95}:)(.*)$',
        line_html,
        flags=re.IGNORECASE
    )
    if m and not m.group(1).strip().startswith("<b>"):
        return f"{wrap_bold(m.group(1))}{m.group(2)}"
    return line_html

def create_word_doc(markdown_text, doc_title="Legal_Document"):
    cleaned = apply_advocate_profile(markdown_text)
    cleaned = re.sub(r'<br\s*/?>', ' — ', cleaned, flags=re.IGNORECASE)
    # Guardrail 1: Fix non-existent "High Court of (Judicature at) New Delhi" -> "High Court of Delhi at New Delhi"
    cleaned = re.sub(
        r'HIGH COURT OF (?:JUDICATURE AT )?NEW DELHI(?: AT NEW DELHI)?',
        'HIGH COURT OF DELHI AT NEW DELHI',
        cleaned,
        flags=re.IGNORECASE
    )
    # Guardrail 2: Fix any duplicate "AT [PLACE] AT [PLACE]"
    cleaned = re.sub(
        r'(IN THE [A-Z\s\(\)]*COURT[^\n]*?)\bAT ([A-Z\s]{3,25}) AT \2\b',
        r'\1AT \2',
        cleaned
    )
    # Guardrail 3: Split merged "I.A. NO. ... IN CIVIL SUIT NO." onto separate lines
    cleaned = re.sub(
        r'(I\.A\.\s*NO\.[^\n]+?)\s+IN\s+(CIVIL SUIT NO\.)',
        r'\1\nIN\n\2',
        cleaned,
        flags=re.IGNORECASE
    )
    # Guardrail 4: Ensure "IN THE MATTER OF:" and "... ROLE" always break onto separate lines
    cleaned = re.sub(r'(IN THE MATTER OF:)\s+', r'\1\n', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(
        r'([^\n])\s+(\.\.\.\s*(?:COMPLAINANT|ACCUSED|PETITIONER|RESPONDENT|PLAINTIFF|DEFENDANT|APPLICANT|\[SELECT))',
        r'\1\n\2',
        cleaned,
        flags=re.IGNORECASE
    )
    cleaned = re.sub(r'^```[a-zA-Z]*\n', '', cleaned.strip())
    cleaned = re.sub(r'\n```$', '', cleaned.strip())

    lines = cleaned.split("\n")
    html_blocks = []
    in_table = False
    table_rows = []
    seen_letterhead_name = False
    in_cause_title = False
    custom_adv_upper = st.session_state.get("adv_name", "").strip().upper()

    ROLE_SET = {
        "COMPLAINANT", "ACCUSED", "ACCUSED PERSON(S)",
        "PETITIONER", "PETITIONER(S)", "RESPONDENT", "RESPONDENT(S)",
        "PLAINTIFF", "DEFENDANT", "PLAINTIFF / APPLICANT", "PLAINTIFF/APPLICANT",
        "DEFENDANT / RESPONDENT", "DEFENDANT/RESPONDENT",
        "APPLICANT / ACCUSED", "APPLICANT/ACCUSED", "APPLICANT",
        "RESPONDENT / STATE", "RESPONDENT/STATE",
        "COMPLAINANT / PETITIONER / PLAINTIFF", "ACCUSED / RESPONDENT / DEFENDANT"
    }

    def flush_table(rows):
        if not rows:
            return ""
        t_html = ["<table>"]
        for r_idx, r in enumerate(rows):
            cells = [format_inline_md(c.strip()) for c in r.strip("|").split("|")]
            tag = "th" if r_idx == 0 else "td"
            row_cells = "".join([f"<{tag}>{c}</{tag}>" for c in cells])
            t_html.append(f"<tr>{row_cells}</tr>")
        t_html.append("</table>")
        return "\n".join(t_html)

    for raw_line in lines:
        line = raw_line.strip()

        if line.startswith("|") and line.endswith("|"):
            if re.match(r'^\|[\s\-\:\|]+\|$', line):
                continue
            in_table = True
            table_rows.append(line)
            continue
        elif in_table:
            html_blocks.append(flush_table(table_rows))
            table_rows = []
            in_table = False

        if not line:
            continue

        if re.match(r'^(\-{3,}|\*{3,}|_{3,})$', line):
            in_cause_title = False
            if len(html_blocks) < 14:
                html_blocks.append("<hr>")
            else:
                html_blocks.append("<br clear=all style='mso-special-character:line-break;page-break-before:always'>")
            continue

        line = re.sub(r'^#{1,4}\s*', '', line)
        plain_upper = re.sub(r'\*+', '', line).strip().upper()
        stripped_role = re.sub(r'^\.\.\.\s*', '', plain_upper).strip()

        # Track whether we are inside a Cause Title block
        if plain_upper.startswith("IN THE MATTER OF:"):
            in_cause_title = True
        elif any(plain_upper.startswith(p) for p in [
            "MOST RESPECTFULLY", "SUPPORTING AFFIDAVIT", "AFFIDAVIT IN SUPPORT",
            "PRE-SUMMONING EVIDENCE", "VAKALATNAMA", "SYNOPSIS OF CASE",
            "COMPLAINT UNDER", "PETITION UNDER", "APPLICATION UNDER",
            "WRITTEN STATEMENT", "SUIT UNDER", "FIR NO."
        ]):
            in_cause_title = False

        # 1. Centered Court Headings, Pleading Titles & Short Top Dispatch Headers
        if (
            plain_upper in ["WITHOUT PREJUDICE", "WITHOUT PREJUDICE:", "LEGAL NOTICE", "INDEX", "SYNOPSIS", "SUPPORTING AFFIDAVIT", "VAKALATNAMA", "IN", "IN:"]
            or any(plain_upper.startswith(p) for p in [
                "IN THE COURT OF", "IN THE HIGH COURT OF", "IN THE SUPREME COURT OF",
                "COMPLAINT CASE NO", "CRIMINAL MISC", "CRL.M.C.", "SUMMARY CIVIL SUIT",
                "CIVIL SUIT", "BAIL APPLICATION NO", "I.A. NO.", "CASE / PETITION NO",
                "CASE / COMPLAINT / PETITION NO", "EXTRAORDINARY CRIMINAL JURISDICTION",
                "(SUIT UNDER ORDER", "COMPLAINT UNDER SECTION", "PETITION UNDER SECTION",
                "APPLICATION UNDER SECTION", "APPLICATION UNDER ORDER", "WRITTEN STATEMENT ON BEHALF",
                "SUIT FOR RECOVERY", "SUIT UNDER ORDER",
                "PRE-SUMMONING EVIDENCE", "AFFIDAVIT IN SUPPORT",
                "LIST OF DOCUMENTS", "LIST OF WITNESSES", "CHRONOLOGICAL LIST OF DATES"
            ])
            or (
                len(plain_upper) < 85 and any(plain_upper.startswith(p) for p in [
                    "VERSUS", "V/S", "VS.", "BY REGISTERED POST"
                ])
            )
        ):
            html_blocks.append(f"<p class='court-center'>{wrap_bold(format_inline_md(line))}</p>")

        # 2. Letterhead Name vs. Bottom Signature Block for [NAME OF ADVOCATE] or Custom Advocate Name
        elif plain_upper.startswith("[NAME OF ADVOCATE]") or (custom_adv_upper and plain_upper == custom_adv_upper):
            if not seen_letterhead_name and len(html_blocks) < 8:
                seen_letterhead_name = True
                html_blocks.append(f"<p class='letterhead-title'>{wrap_bold(format_inline_md(line))}</p>")
            else:
                html_blocks.append(f"<p class='sig-block'>{wrap_bold(format_inline_md(line))}</p>")

        # 3. Automatic Solid Divider Under Top Letterhead Email/Mobile Line
        elif plain_upper.startswith("EMAIL:") and len(html_blocks) < 12:
            html_blocks.append(f"<p class='left-line'>{format_inline_md(line)}</p>")
            html_blocks.append("<hr>")

        # 4. Top Notice Ref. No. & Date Block (Right-Aligned at Top of Notice/Reply)
        elif (plain_upper.startswith("REF. NO") or plain_upper.startswith("DATE:")) and len(html_blocks) < 16:
            html_blocks.append(f"<p class='date-ref-line'>{wrap_bold(format_inline_md(line))}</p>")

        # 5. Addressee "To," Block & "IN THE MATTER OF:"
        elif plain_upper in ["TO,", "TO:"] or plain_upper.startswith("IN THE MATTER OF:"):
            html_blocks.append(f"<p class='spaced-label'>{wrap_bold(format_inline_md(line))}</p>")

        elif plain_upper in ["SIR/MADAM,", "DEAR SIR/MADAM,", "SIR / MADAM,", "MOST RESPECTFULLY SHOWETH:"]:
            html_blocks.append(f"<p class='salutation-line'>{wrap_bold(format_inline_md(line))}</p>")

        # 6. Cause Title Party Role Labels (Always right-aligned with leading '...' dots & tight spacing)
        elif plain_upper.startswith("...") or (in_cause_title and stripped_role in ROLE_SET):
            display_role = line if line.strip().startswith("...") else f"... {line.strip()}"
            html_blocks.append(f"<p class='right-label'>{wrap_bold(format_inline_md(display_role))}</p>")

        # 7. Notice Sign-Off ("Yours faithfully,") & "THROUGH"
        elif plain_upper in ["YOURS FAITHFULLY,", "YOURS TRULY,", "FILED BY:", "THROUGH", "THROUGH:", "IDENTIFIED & ACCEPTED BY:"]:
            html_blocks.append(f"<p class='signoff-line'>{wrap_bold(format_inline_md(line))}</p>")

        # 8. Bottom Litigant / Deponent Signature Block (Right-aligned with signature space above)
        elif stripped_role in ROLE_SET or plain_upper == "DEPONENT":
            html_blocks.append(f"<p class='court-sig-right'>{wrap_bold(format_inline_md(stripped_role if plain_upper != 'DEPONENT' else line))}</p>")

        # 9. Subject Box (Bold & Indented)
        elif plain_upper.startswith("SUBJECT:") or plain_upper.startswith("SUB:"):
            html_blocks.append(f"<p class='subject-box'>{wrap_bold(format_inline_md(line))}</p>")

        # 10. Major Section Headings
        elif any(plain_upper.startswith(p) for p in [
            "PART I", "PART II", "PART III", "SECTION A", "SECTION B",
            "PRELIMINARY STATEMENT", "PRELIMINARY OBJECTIONS", "PARAWISE REPLY ON MERITS",
            "PRAYER", "VERIFICATION", "SYNOPSIS OF CASE", "CLIENT(S) / EXECUTANT(S)"
        ]):
            html_blocks.append(f"<p class='sec-heading'>{wrap_bold(format_inline_md(line))}</p>")

        # 11. Short Left-Aligned Lines (Addresses, FIR metadata, Place/Date at bottom, Counsel details) -> NEVER JUSTIFY
        elif len(line) < 95 and not re.match(r'^(\d+(?:\.\d+)?\.|\([a-z]\)|-\s|•\s|GROUND\s+[A-Z]|QUESTION\s+[A-Z]|Reply to Para|Without prejudice|KNOW ALL|IN WITNESS)', line, re.IGNORECASE):
            html_blocks.append(f"<p class='left-line'>{format_inline_md(line)}</p>")

        # 12. Full Legal Body Paragraphs & Numbered Clauses -> Justified + Auto-Bold Lead-In
        else:
            line = re.sub(r'^[-•]\s+', '', line)
            formatted_body = auto_bold_lead_in(format_inline_md(line))
            html_blocks.append(f"<p class='body-para'>{formatted_body}</p>")

    if in_table:
        html_blocks.append(flush_table(table_rows))

    html_content = "\n".join(html_blocks)

    word_xml = f"""<html xmlns:o='urn:schemas-microsoft-com:office:office'
          xmlns:w='urn:schemas-microsoft-com:office:word'
          xmlns='http://www.w3.org/TR/REC-html40'>
    <head>
        <meta charset="utf-8">
        <title>{doc_title}</title>
        <style>
            @page {{
                size: 8.5in 11.0in;
                margin: 1.0in 1.0in 1.0in 1.25in;
            }}
            body {{
                font-family: 'Times New Roman', serif;
                font-size: 12pt;
                color: #000000;
            }}
            p.court-center {{
                text-align: center;
                line-height: 1.4;
                margin-top: 4pt;
                margin-bottom: 6pt;
                font-size: 12pt;
                text-decoration: underline;
            }}
            p.letterhead-title {{
                text-align: left;
                line-height: 1.35;
                margin-top: 10pt;
                margin-bottom: 2pt;
                font-size: 13pt;
            }}
            p.date-ref-line {{
                text-align: right;
                line-height: 1.35;
                margin-top: 3pt;
                margin-bottom: 3pt;
                font-size: 12pt;
            }}
            p.spaced-label {{
                text-align: left;
                line-height: 1.35;
                margin-top: 12pt;
                margin-bottom: 3pt;
                font-size: 12pt;
            }}
            p.salutation-line {{
                text-align: left;
                line-height: 1.35;
                margin-top: 12pt;
                margin-bottom: 8pt;
                font-size: 12pt;
            }}
            p.right-label {{
                text-align: right;
                line-height: 1.35;
                margin-top: 2pt;
                margin-bottom: 8pt;
                font-size: 12pt;
            }}
            p.subject-box {{
                text-align: justify;
                line-height: 1.45;
                margin-top: 14pt;
                margin-bottom: 14pt;
                margin-left: 18pt;
                margin-right: 18pt;
                font-size: 12pt;
            }}
            p.sec-heading {{
                text-align: left;
                line-height: 1.45;
                margin-top: 14pt;
                margin-bottom: 8pt;
                font-size: 12pt;
                text-decoration: underline;
            }}
            p.left-line {{
                text-align: left;
                line-height: 1.35;
                margin-top: 2pt;
                margin-bottom: 3pt;
                font-size: 12pt;
            }}
            p.signoff-line {{
                text-align: left;
                line-height: 1.35;
                margin-top: 14pt;
                margin-bottom: 4pt;
                font-size: 12pt;
            }}
            p.sig-block {{
                text-align: left;
                line-height: 1.35;
                margin-top: 18pt;
                margin-bottom: 2pt;
                font-size: 12pt;
            }}
            p.court-sig-right {{
                text-align: right;
                line-height: 1.35;
                margin-top: 28pt;
                margin-bottom: 6pt;
                font-size: 12pt;
            }}
            p.body-para {{
                text-align: justify;
                line-height: 1.5;
                margin-top: 0pt;
                margin-bottom: 10pt;
                font-size: 12pt;
            }}
            table {{
                border-collapse: collapse;
                width: 100%;
                margin-top: 10pt;
                margin-bottom: 12pt;
            }}
            th {{
                border: 1px solid #000000;
                background-color: #F2F2F2;
                padding: 6pt 8pt;
                text-align: left;
                font-weight: bold;
                font-size: 11pt;
            }}
            td {{
                border: 1px solid #000000;
                padding: 6pt 8pt;
                text-align: left;
                vertical-align: top;
                font-size: 11pt;
            }}
            hr {{
                border: 0;
                border-top: 1.5pt solid #000000;
                margin: 8pt 0 10pt 0;
            }}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>"""
    return word_xml.encode("utf-8")

# 7. MULTI-KEY POOL LOADER & ZERO-DOWNTIME MODEL ROUTER
def get_api_key_pool(user_input_key=""):
    if user_input_key.strip():
        return [k.strip() for k in user_input_key.split(",") if k.strip()]
    try:
        secret_val = st.secrets.get("GEMINI_API_KEY", "")
        if isinstance(secret_val, list):
            return [str(k).strip() for k in secret_val if str(k).strip()]
        return [k.strip() for k in str(secret_val).split(",") if k.strip()]
    except Exception:
        return []

def call_model(model_name, api_key_or_pool, payload):
    keys = api_key_or_pool if isinstance(api_key_or_pool, list) else [k.strip() for k in str(api_key_or_pool).split(",") if k.strip()]
    if not keys:
        return {"success": False, "model": model_name, "error": "No API Key configured", "time": 0.0}

    shuffled_keys = keys.copy()
    random.shuffle(shuffled_keys)

    start_time = time.time()
    last_error = ""

    for attempt_key in shuffled_keys:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={attempt_key}"
        for _ in range(2):
            try:
                res = requests.post(
                    url,
                    headers={"Content-Type": "application/json"},
                    json=payload,
                    timeout=60
                )
                elapsed = time.time() - start_time
                if res.status_code == 200:
                    data = res.json()
                    text = data['candidates'][0]['content']['parts'][0]['text']
                    return {"success": True, "model": model_name, "text": text, "time": elapsed}
                elif res.status_code in [429, 503]:
                    last_error = f"{res.status_code} (Quota/Busy)"
                    time.sleep(0.9 + random.uniform(0.1, 0.5))
                    continue
                else:
                    last_error = f"{res.status_code}"
                    break
            except Exception as e:
                last_error = str(e)
                break

    elapsed = time.time() - start_time
    return {"success": False, "model": model_name, "error": last_error, "time": elapsed}

# 8. DECLUTTERED CHAMBERS SIDEBAR (EDITORIAL HARVEY-STYLE WORKSPACE — ALL PARAMETERS INTACT)
with st.sidebar:
    cloud_keys = get_api_key_pool("")

    # SECTION I: PRIMARY DOCKET & AUDIT (AGENT NETRA & VIDHI)
    st.markdown("### I. Case Docket (NETRA & VIDHI)")
    uploaded_pdfs = st.file_uploader(
        "Upload Notice, FIR, Plaint, Contract, or Case File(s)",
        type=["pdf"],
        accept_multiple_files=True,
        help="Upload 1 or more PDFs (NI Act, Criminal FIR/Bail, Civil CPC Plaint, or Contract) to audit, or enter facts in the console."
    )

    trigger_audit = False

    if uploaded_pdfs:
        current_sig = "|".join([f"{f.name}:{f.size}" for f in uploaded_pdfs])
        if current_sig != st.session_state.docket_signature:
            with st.spinner("Agent NETRA: Indexing Case Docket & Exhibits..."):
                st.session_state.docket_signature = current_sig
                st.session_state.raw_generated_draft = ""
                st.session_state.generated_draft = ""
                st.session_state.generated_draft_title = ""
                combined_text_blocks = []
                vision_files = []
                total_p = 0
                file_badges = []

                for pdf_file in uploaded_pdfs:
                    try:
                        raw_bytes = pdf_file.getvalue()
                        reader = PdfReader(pdf_file)
                        num_p = len(reader.pages)
                        total_p += num_p

                        extracted_pages = []
                        for idx, page in enumerate(reader.pages):
                            page_txt = page.extract_text() or ""
                            if page_txt.strip():
                                tag = f"[PAGE {idx + 1}]" if len(uploaded_pdfs) == 1 else f"[{pdf_file.name} | PAGE {idx + 1}]"
                                extracted_pages.append(f"\n--- {tag} ---\n{page_txt}")

                        doc_text = "\n".join(extracted_pages).strip()
                        if len(doc_text) > 30:
                            combined_text_blocks.append(f"\n=== DOCUMENT: {pdf_file.name} ===\n{doc_text}")
                            file_badges.append(f"• {pdf_file.name} ({num_p}p)")
                        else:
                            vision_files.append({
                                "name": pdf_file.name,
                                "base64": base64.b64encode(raw_bytes).decode("utf-8")
                            })
                            file_badges.append(f"• {pdf_file.name} ({num_p}p Scanned)")
                    except Exception:
                        raw_bytes = pdf_file.getvalue()
                        vision_files.append({
                            "name": pdf_file.name,
                            "base64": base64.b64encode(raw_bytes).decode("utf-8")
                        })
                        total_p += 1
                        file_badges.append(f"• {pdf_file.name} (Scanned)")

                st.session_state.docket_text = "\n".join(combined_text_blocks).strip()
                st.session_state.docket_vision_files = vision_files
                st.session_state.total_pages = total_p
                st.session_state.docket_summary = "<br>".join(file_badges)

        st.markdown(
            f"<div class='docket-badge'>"
            f"<b>Active Docket ({st.session_state.total_pages} Page(s)):</b><br>"
            f"{st.session_state.docket_summary}"
            f"</div>",
            unsafe_allow_html=True
        )
        trigger_audit = st.button("Audit Docket & Limitation (VIDHI)", use_container_width=True, type="primary")
    else:
        st.session_state.docket_text = ""
        st.session_state.docket_vision_files = []
        st.session_state.docket_signature = ""
        st.session_state.docket_summary = ""
        st.session_state.total_pages = 0

    # SECTION II: SENIOR PLEADING ENGINE (AGENT LEKHAK — 11 BLUEPRINTS)
    st.markdown("### II. Pleading Engine (LEKHAK)")
    with st.form("draft_engine_form", border=False):
        draft_type = st.selectbox(
            "Select Legal Instrument (11 Blueprints)",
            list(DRAFT_BLUEPRINTS.keys())
        )
        trigger_draft = st.form_submit_button("Draft Pleading (LEKHAK)", use_container_width=True)

    # Always re-stamp raw_generated_draft with current session_state letterhead before rendering download button
    if st.session_state.raw_generated_draft:
        st.session_state.generated_draft = apply_advocate_profile(st.session_state.raw_generated_draft)
        if st.session_state.messages and st.session_state.messages[-1]["role"] == "assistant":
            st.session_state.messages[-1]["content"] = st.session_state.generated_draft

    if st.session_state.generated_draft:
        safe_filename = re.sub(r'[^A-Za-z0-9]+', '_', st.session_state.generated_draft_title).strip('_') + ".doc"
        st.download_button(
            label="Download MS Word Pleading (.doc)",
            data=create_word_doc(st.session_state.generated_draft, st.session_state.generated_draft_title),
            file_name=safe_filename,
            mime="application/msword",
            use_container_width=True
        )
        st.caption("Counsel Review: Verify bracketed placeholders and dates in MS Word prior to filing.")

    # SECTION III: CLERK & CLIENT DISPATCH (COLLAPSIBLE DRAWER — AGENT DOOT)
    with st.expander("III. Clerk & Client Dispatch (DOOT)", expanded=bool(st.session_state.doot_whatsapp_msg)):
        doot_deadline_type = st.selectbox(
            "Statutory Deadline / Alert Type",
            [
                "15-Day Notice Cure Expiry (Sec 138(c) NI Act)",
                "30-Day Notice Dispatch Limit (Sec 138(b) NI Act)",
                "1-Month Complaint Filing Limit (Sec 142(1)(b))",
                "30/90-Day Written Statement Limit (Order VIII Rule 1 CPC)",
                "24-Hour Ex-Parte Injunction Compliance (Order XXXIX Rule 3 CPC)",
                "30-Day Arbitrator Appointment Window (Sec 11/21 A&C Act)",
                "Sec 482/483 BNSS Bail / Sec 528 BNSS High Court Hearing"
            ]
        )
        doot_date = st.date_input("Statutory Deadline / Hearing Date", value=datetime.today() + timedelta(days=15))
        trigger_doot = st.button("Prepare Client Briefing & Alert", use_container_width=True)

        if st.session_state.doot_whatsapp_msg:
            st.text_area("Client Briefing (WhatsApp)", st.session_state.doot_whatsapp_msg, height=135)
            encoded_wa = urllib.parse.quote(st.session_state.doot_whatsapp_msg)
            st.link_button("Dispatch via WhatsApp", f"https://wa.me/?text={encoded_wa}", use_container_width=True)
            st.download_button(
                label="Download Calendar Alert (.ics)",
                data=st.session_state.doot_calendar_ics,
                file_name="Nyaya_Agent_Statutory_Deadline.ics",
                mime="text/calendar",
                use_container_width=True
            )

    # SECTION IV: CHAMBERS LETTERHEAD & ENGINE SETUP (KEY-BOUND FOR INSTANT STAMPING)
    with st.expander("IV. Chambers Letterhead & Engine Setup", expanded=not bool(cloud_keys)):
        st.caption("Advocate Letterhead Lock (Stamps Notices, Pleadings & Vakalatnama)")
        st.text_input("Advocate Full Name", key="adv_name")
        st.text_input("Bar Council Enrollment No.", key="adv_enroll")
        st.text_input("Chamber / Office Address", key="adv_chamber")
        st.text_input("Official Email ID", key="adv_email")
        st.text_input("Mobile Number", key="adv_mobile")

        if st.button("Save & Stamp Letterhead", use_container_width=True):
            if st.session_state.raw_generated_draft:
                st.session_state.generated_draft = apply_advocate_profile(st.session_state.raw_generated_draft)
                if st.session_state.messages and st.session_state.messages[-1]["role"] == "assistant":
                    st.session_state.messages[-1]["content"] = st.session_state.generated_draft
            st.rerun()

        if st.session_state.adv_name.strip():
            st.caption(
                f"✓ Active: {st.session_state.adv_name.strip()} | "
                f"{st.session_state.adv_email.strip() or 'No Email'} | "
                f"{st.session_state.adv_mobile.strip() or 'No Mobile'}"
            )

        st.markdown("---")
        user_api_key = st.text_input("Google API Key", type="password")
        api_key_pool = get_api_key_pool(user_api_key)
        if cloud_keys and not user_api_key.strip():
            st.caption(f"Chambers Cloud Key Active ({len(cloud_keys)} Key Pool)")

        routing_mode = st.radio(
            "Inference Mode",
            [
                "High Precision (3.8 → 3.6 → 3.1-Pro → 3.5)",
                "Parallel Race (3.6 → 3.5-Flash)"
            ],
            index=1
        )

    # HANDLE AGENT DOOT EXECUTION
    if trigger_doot:
        if not st.session_state.messages and not st.session_state.docket_text:
            st.warning("Run a Case Audit or enter case facts first so Agent DOOT can prepare the client briefing.")
        elif not api_key_pool:
            st.error("Please configure your Google API Key in Section IV or Streamlit Secrets.")
        else:
            with st.spinner("Agent DOOT: Preparing Client Briefing & Calendar Alert..."):
                case_ctx = "\n\n".join([f"{m['role'].upper()}: {m['content']}" for m in st.session_state.messages[-4:]])
                if not case_ctx and st.session_state.docket_text:
                    case_ctx = st.session_state.docket_text[:8000]
                doot_prompt = f"""
                You are Agent DOOT (Autonomous Chambers Law Clerk). Based on the case audit/facts below, write a crisp, professional 5-line WhatsApp update for the Lawyer to send to their Client:
                - Line 1: *⚖️ CASE STATUS UPDATE — CHAMBERS BRIEFING*
                - Line 2: *Matter / Subject:* (Parties & Core Dispute/Instrument)
                - Line 3: *Legal Audit Verdict:* (1-sentence summary of key statutory finding)
                - Line 4: *Immediate Next Action:* (What pleading/step we are taking next)
                - Line 5: *Key Statutory Date:* {doot_deadline_type} on {doot_date.strftime('%d %b %Y')}.
                Keep it under 95 words, plain WhatsApp formatting (*bold*), no markdown tables.

                CASE CONTEXT:
                {case_ctx[:15000]}
                """
                doot_payload = {
                    "contents": [{"role": "user", "parts": [{"text": doot_prompt}]}],
                    "generationConfig": {"temperature": 0.1}
                }
                for m_name in ["gemini-3.6-flash", "gemini-3.5-flash", "gemini-2.5-flash"]:
                    res = call_model(m_name, api_key_pool, doot_payload)
                    if res["success"]:
                        st.session_state.doot_whatsapp_msg = res["text"].strip()
                        st.session_state.doot_calendar_ics = create_ics_alert(
                            doot_deadline_type,
                            doot_date,
                            st.session_state.doot_whatsapp_msg
                        )
                        st.rerun()
                        break

    st.markdown("---")
    if st.button("New Matter / Clear Record", use_container_width=True):
        st.session_state.messages = []
        st.session_state.raw_generated_draft = ""
        st.session_state.generated_draft = ""
        st.session_state.generated_draft_title = ""
        st.session_state.pending_request = None
        st.session_state.doot_whatsapp_msg = ""
        st.session_state.doot_calendar_ics = ""
        st.rerun()

# 9. DISPLAY CONVERSATION HISTORY
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 10. CAPTURE USER ACTION (CHAT, AUDIT, OR DRAFT) & LOCK IN SESSION STATE
chat_prompt = st.chat_input("Enter case facts (NI Act, Criminal FIR/Bail, Civil CPC, or Contract/Arbitration), statutory queries, or docket questions...")

if trigger_audit and st.session_state.docket_signature:
    st.session_state.messages = []
    st.session_state.raw_generated_draft = ""
    st.session_state.generated_draft = ""
    st.session_state.generated_draft_title = ""
    audit_prompt = (
        "**Agent Handoff (`NETRA → VIDHI` — Multi-Practice Procedural & Limitation Audit):** Execute MODE 2 for the uploaded document(s). "
        "Verify all statutory timelines automatically, list every genuine legal/factual defect or ground clearly with exact page/paragraph citations, "
        "and under Section 3 state the immediate next procedural step and exact **Agent LEKHAK** sidebar document to generate for "
        "BOTH **Defense/Respondent/Accused** and **Complainant/Plaintiff/Claimant**."
    )
    st.session_state.messages.append({"role": "user", "content": audit_prompt})
    st.session_state.pending_request = {"is_draft": False, "draft_type": None}
    st.rerun()

elif trigger_draft:
    if not st.session_state.messages and not st.session_state.docket_signature:
        st.warning("Please upload a PDF docket or enter case facts in the console before generating a pleading.")
    else:
        draft_prompt = f"**Agent Handoff (`VIDHI → LEKHAK` — Senior Pleading Drafter):** Generate `{draft_type}`"
        st.session_state.messages.append({"role": "user", "content": draft_prompt})
        st.session_state.pending_request = {"is_draft": True, "draft_type": draft_type}
        st.rerun()

elif chat_prompt:
    st.session_state.messages.append({"role": "user", "content": chat_prompt})
    st.session_state.pending_request = {"is_draft": False, "draft_type": None}
    st.rerun()

# 11. RUN AI ENGINE (SURVIVES ANY WIDGET INTERACTION)
if st.session_state.pending_request:
    is_draft_generation = st.session_state.pending_request["is_draft"]
    active_draft_type = st.session_state.pending_request["draft_type"] or draft_type

    with st.chat_message("assistant"):
        if not api_key_pool:
            st.session_state.messages.pop()
            st.session_state.pending_request = None
            st.error("Please enter your Google API Key in Section IV of the sidebar or configure `GEMINI_API_KEY` in Streamlit Secrets.")
        else:
            spinner_text = (
                f"Agent LEKHAK: Drafting {active_draft_type}..."
                if is_draft_generation
                else "Agent VIDHI: Auditing Case Record & Statutory Timelines..."
            )
            with st.spinner(spinner_text):
                try:
                    gemini_contents = []

                    # BRANCH A: DEDICATED SINGLE-DOCUMENT DRAFTING ENGINE (AGENT LEKHAK)
                    if is_draft_generation:
                        selected_blueprint = DRAFT_BLUEPRINTS[active_draft_type]
                        prior_context = "\n\n".join([
                            f"{m['role'].upper()}:\n{m['content']}"
                            for m in st.session_state.messages[:-1]
                        ])
                        parts_list = []
                        for v_file in st.session_state.docket_vision_files:
                            parts_list.append({
                                "inline_data": {
                                    "mime_type": "application/pdf",
                                    "data": v_file["base64"]
                                }
                            })
                        docket_block = (
                            f"\n\n=== UPLOADED CASE DOCKET ===\n{st.session_state.docket_text[:180000]}\n=== END DOCKET ===\n"
                            if st.session_state.docket_text else ""
                        )
                        draft_instruction = f"""
                        You are Agent LEKHAK, an elite Indian Legal Drafting Engine receiving a structured case handoff from Agent NETRA and Agent VIDHI.
                        Generate ONLY the single requested legal instrument below: "{active_draft_type}".

                        STRICT LEGAL & ETHICAL COMPLIANCE RULES:
                        1. Output ONLY the formal legal document text itself following the exact verbatim paragraphs and structure in the Blueprint below. Do NOT summarize, skip, or truncate any paragraph of the Blueprint.
                        2. Replace every `{{{{...}}}}` instruction with the exact facts, party names, dates, amounts, and legal grounds from the Case Docket and Audit History below. NEVER output any `{{{{...}}}}` curly-brace instructions in your final text.
                        3. NEVER write "Nyaya-AI", "Nyaya-Agent", or "Senior Advocate" anywhere, and never write "Supreme Court of India" in the Advocate letterhead or signature block. Keep the bracketed counsel placeholders (`[NAME OF ADVOCATE]`, `[INSERT ENROLLMENT NO.]`, `[INSERT CHAMBER / OFFICE ADDRESS]`, `[INSERT EMAIL]`, `[INSERT MOBILE NO.]`) intact so the deterministic letterhead stamper can populate them.
                        4. STRICT ANTI-FABRICATION RULE: Populate every known fact from the record, but NEVER invent or guess any date, father's name, residential address, bank branch, police station, invoice number, or case number that is missing from the record—always retain the bold uppercase bracketed placeholder (e.g., `[INSERT COMPLETE ADDRESS]`, `[INSERT FIR NO.]`, `[INSERT DATE]`) for any missing fact.

                        {selected_blueprint}
                        {docket_block}
                        === PRIOR CASE AUDIT & FACTS (FROM AGENT VIDHI) ===
                        {prior_context}
                        """
                        parts_list.append({"text": draft_instruction})
                        gemini_contents.append({"role": "user", "parts": parts_list})

                    # BRANCH B: STANDARD CHAT OR PDF AUDIT FLOW (AGENT VIDHI)
                    else:
                        for i, msg in enumerate(st.session_state.messages):
                            api_role = "user" if msg["role"] == "user" else "model"
                            text = msg["content"]
                            parts_list = []

                            if i == 0 and api_role == "user":
                                for v_file in st.session_state.docket_vision_files:
                                    parts_list.append({
                                        "inline_data": {
                                            "mime_type": "application/pdf",
                                            "data": v_file["base64"]
                                        }
                                    })

                                if st.session_state.docket_text:
                                    pdf_context = (
                                        f"\n\n=== UPLOADED CASE DOCKET ({st.session_state.total_pages} Pages) ===\n"
                                        f"{st.session_state.docket_text[:180000]}\n"
                                        f"=== END OF DOCKET ===\n"
                                    )
                                    text = f"{SYSTEM_ROLE}{pdf_context}\n\nLawyer's Request:\n{text}"
                                    parts_list.append({"text": text})
                                elif st.session_state.docket_vision_files:
                                    text = f"{SYSTEM_ROLE}\n\nAnalyze the attached scanned PDF docket.\nLawyer's Request:\n{text}"
                                    parts_list.append({"text": text})
                                else:
                                    text = f"{SYSTEM_ROLE}\n\nLawyer's Request:\n{text}"
                                    parts_list.append({"text": text})
                            else:
                                parts_list.append({"text": text})

                            gemini_contents.append({"role": api_role, "parts": parts_list})

                    payload = {
                        "contents": gemini_contents,
                        "generationConfig": {"temperature": 0.0}
                    }

                    winner = None
                    errors = []

                    # OPTION 1: HIGH MODE (TOP PRO & LATEST FULL MODELS + CROSS-GEN SAFETY NET)
                    if "High" in routing_mode:
                        high_models = [
                            "gemini-3.8-pro",
                            "gemini-3.8-flash",
                            "gemini-3.6-pro",
                            "gemini-3.1-pro",
                            "gemini-3.6-flash",
                            "gemini-3.5-flash",
                            "gemini-2.5-pro",
                            "gemini-2.5-flash"
                        ]
                        for model in high_models:
                            result = call_model(model, api_key_pool, payload)
                            if result["success"]:
                                winner = result
                                break
                            else:
                                errors.append(f"{result['model']} ({result['error']})")
                        mode_badge = "High Precision"

                    # OPTION 2: PARALLEL RACE (FULL FLASH MODELS ONLY — PREVENTS LITE TRUNCATION ON LONG PLEADINGS)
                    else:
                        race_models = [
                            "gemini-3.6-flash",
                            "gemini-3.5-flash",
                            "gemini-2.5-flash"
                        ]
                        executor = ThreadPoolExecutor(max_workers=len(race_models))
                        futures = [executor.submit(call_model, model, api_key_pool, payload) for model in race_models]
                        for future in as_completed(futures):
                            result = future.result()
                            if result["success"]:
                                winner = result
                                break
                            else:
                                errors.append(f"{result['model']} ({result['error']})")
                        executor.shutdown(wait=False, cancel_futures=True)
                        mode_badge = "Parallel Race"

                    if winner:
                        raw_output = re.sub(r'<br\s*/?>', ' — ', winner["text"], flags=re.IGNORECASE)
                        if is_draft_generation:
                            st.session_state.raw_generated_draft = raw_output
                            clean_output = apply_advocate_profile(raw_output)
                            st.session_state.generated_draft = clean_output
                            st.session_state.generated_draft_title = active_draft_type
                        else:
                            clean_output = raw_output

                        st.markdown(clean_output)
                        docket_tag = f" | {st.session_state.total_pages}p Docket" if st.session_state.total_pages else ""
                        if is_draft_generation:
                            agent_badge = "Pipeline: `NETRA → VIDHI → LEKHAK`" if st.session_state.total_pages else "Pipeline: `VIDHI → LEKHAK`"
                        else:
                            agent_badge = "Pipeline: `NETRA → VIDHI`" if st.session_state.total_pages else "Agent: `VIDHI`"

                        st.caption(f"{agent_badge} | {mode_badge} | `{winner['model']}` ({winner['time']:.2f}s){docket_tag}")
                        st.session_state.messages.append({"role": "assistant", "content": clean_output})
                        st.session_state.pending_request = None
                        st.rerun()
                    else:
                        st.session_state.messages.pop()
                        st.session_state.pending_request = None
                        st.error("All model clusters busy:\n" + "\n".join(errors))

                except Exception as e:
                    st.session_state.messages.pop()
                    st.session_state.pending_request = None
                    st.error(f"System Error: {e}")
