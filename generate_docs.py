import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from docx import Document

os.makedirs("docs", exist_ok=True)

# Document 1: Privacy Policy (PDF)
privacy_policy_text = """
GlobalTech Solutions Privacy Policy
Effective Date: January 1, 2024

1. Introduction
Welcome to GlobalTech Solutions ("we", "our", or "us"). We are committed to protecting your privacy and ensuring that your personal data is handled in a safe and responsible manner. This Privacy Policy outlines how we collect, use, disclose, and protect your information when you interact with our website, mobile applications, and software services.

2. Information We Collect
We collect several types of information from and about users of our services, including:
- Personal Identifiable Information (PII): Name, postal address, e-mail address, telephone number, and payment information.
- Non-Personal Information: Browser type, operating system, IP address, and website usage data.
- Behavioral Data: Information about how you use our platform, including search queries, clickstream data, and interaction history.

3. How We Use Your Information
We use the information we collect for various purposes, including to:
- Provide, maintain, and improve our services.
- Process transactions and send related information, including confirmations and receipts.
- Send you technical notices, updates, security alerts, and support and administrative messages.
- Respond to your comments, questions, and requests and provide customer service.
- Monitor and analyze trends, usage, and activities in connection with our services.

4. Data Sharing and Disclosure
We may share personal information as follows or as otherwise described in this Privacy Policy:
- With vendors, consultants, and other service providers who need access to such information to carry out work on our behalf.
- In response to a request for information if we believe disclosure is in accordance with, or required by, any applicable law, regulation, or legal process.
- If we believe your actions are inconsistent with our user agreements or policies, or to protect the rights, property, and safety of GlobalTech Solutions or others.

5. Data Security
We implement a variety of security measures to maintain the safety of your personal information when you place an order or enter, submit, or access your personal information. These measures include SSL encryption, firewalls, and secure server hosting. However, please be aware that no method of transmission over the internet, or method of electronic storage, is 100% secure. 

6. Exceptions and Conditional Rules
- If you are a resident of the European Economic Area (EEA), you have certain data protection rights. We aim to take reasonable steps to allow you to correct, amend, delete, or limit the use of your Personal Data.
- If you request the deletion of your data, we may retain certain information as required by law or for legitimate business purposes.
- In the event of a merger, acquisition, or sale of all or a portion of our assets, you will be notified via email and/or a prominent notice on our website of any change in ownership or uses of your personal information, as well as any choices you may have regarding your personal information.

7. Penalties for Misuse
Any user found attempting to bypass our security measures, scraping data without authorization, or otherwise misusing the platform to gather personal information of other users will face immediate account termination. Furthermore, GlobalTech Solutions reserves the right to pursue legal action and seek damages up to $100,000 for systemic abuse or data breaches caused by intentional user misconduct.

8. Changes to This Privacy Policy
We may update our Privacy Policy from time to time. We will notify you of any changes by posting the new Privacy Policy on this page. You are advised to review this Privacy Policy periodically for any changes. Changes to this Privacy Policy are effective when they are posted on this page.

9. Contact Us
If you have any questions about this Privacy Policy, please contact us at privacy@globaltechsolutions.com or via mail at 123 Tech Lane, Innovation City, TX 75001.
""" * 2  # Doubling text to ensure >= 500 words/2 pages

# Document 2: Loan/EMI Agreement (DOCX)
loan_agreement_text = """
Standard Personal Loan and EMI Agreement
Agreement Date: May 15, 2024
Lender: Vertex Financial Services Ltd.
Borrower: John Doe

1. Loan Amount and Disbursement
The Lender agrees to loan the Borrower the principal sum of $50,000 (Fifty Thousand Dollars). The Loan Amount shall be disbursed to the Borrower's designated bank account within three (3) business days following the execution of this Agreement.

2. Interest Rate and Repayment
The Borrower agrees to repay the Loan Amount along with interest calculated at an annual percentage rate (APR) of 8.5%. The repayment shall be made in 60 equal monthly installments (EMI) of $1,025.83.
Payments are due on the 1st of every month, commencing on June 1, 2024. All payments must be made electronically via direct debit or wire transfer to the Lender's specified account.

3. Late Payment Penalties
If the Borrower fails to make an EMI payment within five (5) grace days from the due date, a late fee of 5% of the overdue EMI amount will be charged.
If the payment remains outstanding for more than 30 days, the interest rate on the outstanding principal balance will increase to a default rate of 12.5% APR until the account is brought current.

4. Prepayment and Early Settlement
The Borrower may prepay the outstanding principal balance in full or in part at any time without incurring a prepayment penalty, provided that the Borrower gives the Lender at least thirty (30) days' written notice of the intent to prepay. In the event of full prepayment, the Borrower shall pay the principal balance and accrued interest up to the date of prepayment.

5. Default and Acceleration Clause
The occurrence of any of the following events shall constitute an Event of Default:
- Failure to make two consecutive EMI payments.
- Filing for bankruptcy or insolvency by the Borrower.
- Misrepresentation of financial information provided during the loan application process.

Upon the occurrence of an Event of Default, the Lender may, at its sole discretion, declare the entire outstanding principal balance, along with accrued interest and fees, immediately due and payable. The Lender reserves the right to initiate legal proceedings to recover the debt and report the default to credit bureaus.

6. Exceptions
- Temporary Deferment: In cases of documented medical emergency or sudden involuntary loss of employment, the Borrower may request a payment deferment of up to two (2) months. This is subject to Lender approval, and interest will continue to accrue during the deferment period.
- Active Military Service: Under the Servicemembers Civil Relief Act, active-duty military personnel may be eligible for a capped interest rate of 6% during their period of service.

7. Governing Law and Dispute Resolution
This Agreement shall be governed by and construed in accordance with the laws of the State of New York. Any disputes arising out of or related to this Agreement shall be resolved through binding arbitration in New York City, in accordance with the rules of the American Arbitration Association.

8. Severability
If any provision of this Agreement is found to be invalid or unenforceable, the remaining provisions shall continue in full force and effect.
""" * 2

# Document 3: Insurance Policy (PDF)
insurance_policy_text = """
Comprehensive Homeowners Insurance Policy
Policy Number: H-987654321
Insured: Jane Smith

Part A: Property Coverage
1. Dwelling Protection
This policy covers the physical structure of the insured's primary residence located at 456 Maple Drive, Springfield, IL 62701, against named perils including fire, lightning, windstorm, hail, and vandalism. The maximum coverage limit for the dwelling is $450,000.
If the dwelling is totally destroyed, the insurer will pay the replacement cost up to the policy limit, subject to a $2,500 deductible.

2. Personal Property
Coverage is provided for the personal belongings of the insured, including furniture, electronics, and clothing, anywhere in the world. The limit for personal property is 50% of the dwelling coverage limit ($225,000). 
High-value items such as jewelry, fine art, and collectibles are subject to a sub-limit of $5,000 per item unless specifically scheduled with an additional premium.

Part B: Liability and Medical Payments
1. Personal Liability
The policy covers up to $300,000 per occurrence for bodily injury or property damage for which the insured is legally liable. This includes incidents occurring on the insured property and actions of the insured elsewhere.

2. Medical Payments to Others
The insurer will pay up to $5,000 per person for necessary medical expenses incurred by a guest who is injured on the insured property, regardless of fault.

Part C: Exclusions and Exceptions
This policy DOES NOT cover loss or damage caused by:
- Floods, surface water, or mudslides (Requires a separate Flood Insurance Policy).
- Earthquakes or earth movement (Requires a separate Earthquake endorsement).
- Wear and tear, gradual deterioration, or inherent vice.
- Acts of terrorism or acts of war.
- Intentional acts committed by or at the direction of the insured.

Exceptions to exclusions:
- If a fire ensues directly from an earthquake, the resulting fire damage is covered up to the policy limits.
- Water damage from a sudden and accidental bursting of plumbing systems is covered, provided the insured has maintained heat in the building or completely drained the system.

Part D: Conditions and Penalties
1. Duty to Report
The insured must notify the insurer of any claim or potential claim within thirty (30) days of the occurrence. Failure to promptly report a claim may result in the denial of coverage.
2. Fraud Penalty
Any claim submitted that is found to contain fraudulent statements or exaggerated damages will result in the immediate cancellation of this policy, denial of the claim, and possible reporting to law enforcement agencies for insurance fraud prosecution.
3. Cancellation
The insurer may cancel this policy for non-payment of premium with a 10-day written notice, or for material misrepresentation with a 30-day written notice.
""" * 2

# Document 4: Terms & Conditions (TXT)
terms_conditions_text = """
CloudSphere Platform Terms and Conditions
Last Updated: November 10, 2023

1. Acceptance of Terms
By creating an account, accessing, or using the CloudSphere Platform ("Service"), you agree to be bound by these Terms and Conditions. If you do not agree to these terms, you may not use the Service.

2. Account Registration and Responsibilities
Users must provide accurate, current, and complete information during the registration process. You are entirely responsible for maintaining the confidentiality of your account credentials. CloudSphere is not liable for any loss or damage arising from your failure to protect your login information.

3. Acceptable Use Policy
You agree not to use the Service to:
- Upload, post, or transmit any content that is unlawful, harmful, threatening, abusive, harassing, defamatory, vulgar, obscene, or invasive of another's privacy.
- Impersonate any person or entity or falsely state or otherwise misrepresent your affiliation with a person or entity.
- Upload, post, or transmit any material that contains software viruses or any other computer code, files, or programs designed to interrupt, destroy, or limit the functionality of any computer software or hardware.

4. Subscription Fees and Billing
The Service is provided on a subscription basis. You will be billed in advance on a recurring and periodic basis (e.g., monthly or annually).
- Late payments: If a payment is not successfully settled, due to expiration, insufficient funds, or otherwise, and you do not cancel your account, we may suspend your access to the service until we have successfully charged a valid payment method.
- Refunds: Subscription fees are non-refundable, except where required by law.

5. Conditional Rules and Service Level Agreement (SLA)
- CloudSphere guarantees a 99.9% uptime for paid subscription tiers. If we fail to meet this SLA, you are eligible for a service credit equal to 10% of your monthly fee.
- Free tier accounts are provided "as-is" without any SLA guarantees and may be subject to rate limiting and temporary suspensions during high-load events.

6. Termination and Penalties
We may terminate or suspend your account and bar access to the Service immediately, without prior notice or liability, under our sole discretion, for any reason whatsoever, including without limitation a breach of the Terms.
If termination is due to a violation of the Acceptable Use Policy (e.g., hosting malicious content), we reserve the right to levy a penalty fee of $500 for administrative and remediation costs and permanently ban you from future use of any CloudSphere services.

7. Limitation of Liability
In no event shall CloudSphere, nor its directors, employees, partners, agents, suppliers, or affiliates, be liable for any indirect, incidental, special, consequential, or punitive damages, including without limitation, loss of profits, data, use, goodwill, or other intangible losses, resulting from (i) your access to or use of or inability to access or use the Service; (ii) any conduct or content of any third party on the Service.

8. Governing Law
These Terms shall be governed and construed in accordance with the laws of California, United States, without regard to its conflict of law provisions.
""" * 2

def create_pdf(filename, text, title):
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    styleN = styles['Normal']
    styleH = styles['Heading1']
    
    story = []
    story.append(Paragraph(title, styleH))
    story.append(Spacer(1, 12))
    
    for para in text.split('\\n\\n'):
        if para.strip():
            story.append(Paragraph(para.replace('\\n', '<br/>'), styleN))
            story.append(Spacer(1, 12))
            
    doc.build(story)

# 1. Privacy Policy PDF
create_pdf("docs/Privacy_Policy.pdf", privacy_policy_text, "Privacy Policy")

# 2. Loan Agreement DOCX
doc = Document()
doc.add_heading('Loan and EMI Agreement', 0)
for para in loan_agreement_text.split('\\n\\n'):
    if para.strip():
        doc.add_paragraph(para.strip())
doc.save("docs/Loan_Agreement.docx")

# 3. Insurance Policy PDF
create_pdf("docs/Insurance_Policy.pdf", insurance_policy_text, "Insurance Policy")

# 4. Terms and Conditions TXT
with open("docs/Terms_and_Conditions.txt", "w") as f:
    f.write(terms_conditions_text)

print("All documents generated successfully.")
