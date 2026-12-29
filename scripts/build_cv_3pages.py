from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether, PageBreak, Table, TableStyle
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from xml.sax.saxutils import escape
import fitz, os

REG='/usr/share/fonts/truetype/lato/Lato-Regular.ttf'
MED='/usr/share/fonts/truetype/lato/Lato-Medium.ttf'
BOLD='/usr/share/fonts/truetype/lato/Lato-Bold.ttf'
BLACK='/usr/share/fonts/truetype/lato/Lato-Heavy.ttf'
for n,f in [('Lato',REG),('LatoM',MED),('LatoB',BOLD),('LatoH',BLACK)]:pdfmetrics.registerFont(TTFont(n,f))
pdfmetrics.registerFontFamily('Lato',normal='Lato',bold='LatoB',italic='Lato',boldItalic='LatoB')
NAVY=HexColor('#1F2636');PURPLE=HexColor('#5A35CE'); MUTED=HexColor('#424C5E');GRAY=HexColor('#6A7282');LINE=HexColor('#DADDE6');PALE=HexColor('#F8F6FD')
PAGE_W,PAGE_H=A4
FILE='docs/Olesya-Levytska-CV.pdf'
styles={}
def st(name,size,leading=None,color=MUTED,font='Lato',spaceBefore=0,spaceAfter=0,keepWithNext=False):
 styles[name]=ParagraphStyle(name,fontName=font,fontSize=size,leading=leading or size*1.32,textColor=color,spaceBefore=spaceBefore,spaceAfter=spaceAfter,keepWithNext=keepWithNext,allowWidows=0,allowOrphans=0)
st('name',24,27,NAVY,'LatoH',spaceAfter=0,keepWithNext=True)
st('role',12.2,16,PURPLE,'LatoB',spaceAfter=5,keepWithNext=True)
st('contacts',9.1,13,MUTED,spaceAfter=1)
st('summary',9.7,13.1,MUTED,spaceAfter=4)
st('mini',9.3,12.5,MUTED,spaceAfter=2)
st('p',9.65,13.25,MUTED,spaceAfter=4)
st('bul',9.55,12.95,MUTED,spaceAfter=4)
st('compact',9.45,12.6,MUTED,spaceAfter=3)
st('header',10.4,13.2,PURPLE,'LatoH',spaceBefore=11,spaceAfter=4,keepWithNext=True)
st('company',12.1,15,NAVY,'LatoH',spaceBefore=9,spaceAfter=1,keepWithNext=True)
st('subtitle',9.8,13,PURPLE,'LatoB',spaceAfter=5,keepWithNext=True)
st('project',10.2,13.5,NAVY,'LatoB',spaceBefore=6,spaceAfter=3,keepWithNext=True)
st('smalltitle',10,13,NAVY,'LatoB',spaceBefore=5,spaceAfter=2,keepWithNext=True)
st('l',9.45,12.5,MUTED,spaceAfter=1)
st('kicker',9,11,PURPLE,'LatoB',spaceBefore=5,spaceAfter=3)

def P(txt,style='p'):return Paragraph(txt,styles[style])
flow=[]
def add(txt,style='p'):flow.append(P(txt,style))
def sp(h):flow.append(Spacer(1,h))
def rule():flow.append(HRFlowable(width='100%',thickness=.65,color=LINE,spaceBefore=0,spaceAfter=4))
def section(title): add(title.upper(),'header');rule()
def company(n,date,role): add(f'{n} <font color="#777F8E" size="10">| {date}</font>','company');add(role,'subtitle')
def project(n,date,desc=None):add(f'{n} <font color="#777F8E" size="9.6">| {date}</font>','project');
def bullet(txt):add('<font color="#5A35CE">&#8226;</font>  '+txt,'bul')
def compact(txt):add(txt,'compact')

def frame(c,doc):
 c.saveState();c.setStrokeColor(LINE);c.setLineWidth(.6);c.line(14*mm,15*mm,PAGE_W-14*mm,15*mm)
 c.setFont('LatoM',9);c.setFillColor(GRAY);c.drawRightString(PAGE_W-14*mm,11.1*mm,f'{doc.page} / 3');c.restoreState()

L='color="#5A35CE"'
# Page 1 - who, where, open to what, and the main current role
add('Olesya Levytska','name');add('Senior Product &amp; UX/UI Designer  |  Design Engineering','role')
add(f'<link href="tel:+447774277746" {L}><b>UK: +44 7774 277746</b></link>  ·  <link href="mailto:olesyalevytskaua@gmail.com" {L}>olesyalevytskaua@gmail.com</link>  ·  <link href="https://wa.me/380977505802" {L}>WhatsApp: +380 97 750 5802</link>','contacts')
add(f'<link href="https://olesyalevytska.com/" {L}>Portfolio: olesyalevytska.com</link>  ·  <link href="https://www.linkedin.com/in/olesya-levytska-321363193/" {L}>LinkedIn</link>  ·  <link href="https://github.com/olesyalevytskaua-ops" {L}>GitHub</link>  ·  <link href="https://olesyalevytska.com/ai-films.html" {L}>AI films</link>  ·  English C1 (professional working proficiency)','contacts')
sp(3)
avail=Table([[P('<font color="#1F2636"><b>Spalding, England, UK</b></font>  ·  <b>Right to work in the UK, no sponsorship required</b>  ·  Available from January 2027<br/><font color="#5A35CE"><b>Open to:</b></font> Senior Product Designer, Product Designer, UX/UI Designer and Design Engineer roles  ·  full-time, contract or freelance  ·  remote or hybrid','mini')]],colWidths=[PAGE_W-28*mm],hAlign='LEFT')
avail.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PALE),('BOX',(0,0),(-1,-1),.5,LINE),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),7)]))
flow.append(avail)
section('Profile')
add('Senior Product &amp; UX/UI Designer with <b>7 years in product and UX design</b>, building on 10 years in business analysis. I design complex, multi-role products end to end: B2B and B2C SaaS, marketplaces, payment and financial workflows, HealthTech and AI-powered experiences. I combine research, analytics and accessible UX/UI with hands-on design engineering: Figma-to-React/Next.js, coded design systems and AI-assisted UI implementation through GitHub PRs.','summary')
section('Selected impact')
impact=[
 ('Design system at scale','65 components, 287 tokens, 84% of screens; hardcoded colours 283 → 0.'),
 ('Shipped UI through GitHub','Product flows and design-system updates in React/Next.js, merged via GitHub PRs.'),
 ('Registration drop-off nearly halved','Funnel analysis exposed a broken social sign-in; flow redesigned around trust.'),
 ('~45% less dev time at handoff','Themeable design system for web and React Native, reported by leadership.'),
]
rows=[]
for i in range(0,4,2):
 rows.append([P(f'<font color="#5A35CE"><b>{h}</b></font><br/>{b}','mini') for h,b in impact[i:i+2]])
t=Table(rows,colWidths=[(PAGE_W-28*mm)/2]*2,hAlign='LEFT')
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PALE),('BOX',(0,0),(-1,-1),.5,LINE),('INNERGRID',(0,0),(-1,-1),.4,LINE),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),7)]))
flow.append(t)
section('Core expertise')
compact('<b>Product &amp; UX:</b> Accessibility (WCAG 2.2 AA), requirements gathering, product discovery and strategy, user interviews, usability testing, personas, user journey maps, service blueprints, process maps, information architecture, user flows, prototyping, A/B testing, product analytics, growth funnels and monetisation.')
compact('<b>Design engineering &amp; delivery:</b> Figma-to-React/Next.js, design systems, component libraries, design tokens, responsive web and mobile, wearables, AI-assisted UI implementation, GitHub PRs, developer handoff, design QA.')
compact('<b>AI &amp; content:</b> AI experience and conversation design, tone of voice, AI-generated ad videos and promo visuals.  <b>Collaboration:</b> stakeholder management, UX workshops, mentoring.')
section('Professional experience')
company('Computools','Sep 2025 – 25 Dec 2026  ·  Remote  ·  Clients in Europe and the US','Senior Product &amp; UX/UI Designer  ·  Design Engineering  ·  Project-based B2B contract')
project('Yacht-management SaaS (client under NDA)','Dec 2025 – 25 Dec 2026')
bullet('<b>Led discovery and cross-role UX architecture</b> for owners, captains, crew, brokers and guests: role-specific dashboards, permissions, journeys and service blueprints for finding and reserving service providers.')
bullet('<b>Designed financial operations and payment workflows</b>: transactions, quotations and large financial data tables, plus Stripe payment UI customised to the product brand.')
bullet('<b>Reduced onboarding friction</b> with Hotjar insights: magic-link guest invitations and progressive data collection.')
bullet('<b>Built a 65-component, 287-token coded design system</b> with Claude Code for light and dark themes, used on 84% of screens. Migrated <b>51 frontend files</b> onto tokens, cutting hardcoded colours <b>283 → 0</b>.')
bullet('<b>Made the system readable for people and our AI agent</b>: rules in <b>DESIGN-SYSTEM.md</b>, tokens in <b>style.css</b>. The agent builds new screens from existing components and extends the system as the product grows.')
bullet('Created <b>29 prototypes across ~18 flows</b>; implemented selected flows in Next.js/React, opened GitHub PRs and iterated after engineering review. Shaped the product tone of voice.')
flow.append(PageBreak())

# Page 2 - Computools continued, Harmoni and Remedy
section('Professional experience · continued')
project('Computools · Vaults1','Sep 2025 – Dec 2025')
compact('Designed end-to-end self-storage discovery, comparison, booking and payment journeys, from research, IA and service blueprints to reusable UI components, dashboards and responsive marketing pages.')
company('The Pause Technologies Inc.','Dec 2024 – Present  ·  Remote  ·  US company','Senior Product &amp; UX/UI Designer  ·  Design Engineering  ·  Ongoing part-time contract  |  Harmoni by ThePause')
compact('Women’s health app for perimenopause and menopause, with symptom and cycle tracking, AI-powered guidance and personalised insights.')
bullet('<b>Shifted decisions from assumptions to evidence</b>: introduced Mixpanel tracking with developers and connected the funnel to RevenueCat subscription data, from first app open to trial conversion.')
bullet('<b>Diagnosed the real conversion barriers</b>: onboarding was strong, while email-OTP sign-up and the paywall caused major losses. Uncovered a broken social login; <b>registration drop-off nearly halved</b> after fixes.')
bullet('<b>Redesigned registration and the paywall around trust</b>: privacy information before health-data entry, separate marketing consent, a personalised paywall and <b>four trust-signal variants for A/B testing</b>.')
bullet('<b>Supported the move to freemium</b> with analytics and user feedback; prepared a 90-day growth plan and a pricing comparison of six competing products for the founders.')
bullet('<b>Led the ThePause → Harmoni rebrand across app and web</b>, with a supportive visual language, shared components and more inclusive onboarding.')
bullet('<b>Designed the Harmoni voice AI experience</b>, including tone-of-voice options for the AI consultant, alongside tracking, journeys, challenges and reports.')
bullet('<b>Created service blueprints and specified WCAG accessibility requirements</b> and handoff behaviour for complex health-data states.')
bullet('<b>Produced AI-generated ad videos, App Store and Reels clips and promo visuals</b> for app marketing, using Higgsfield, Kling and Figma.')
company('Remedy Product Studio','Jan 2022 – Nov 2024','UI/UX Designer  ·  Product studio building products for US clients')
bullet('<b>Owned product design from discovery to delivery</b>: user research, competitor analysis, personas, user journey maps, process maps, IA, wireframes, prototyping, design systems and production handoff.')
bullet('<b>Designed multi-role experiences</b> for patients, clinicians and administrators, translating clinical, business and WCAG accessibility requirements into clear workflows.')
bullet('<b>Established a cross-project component contribution process</b> with engineers. Ran UX heuristics workshops for designers, PMs and developers, led design reviews and mentored designers 1:1.')
add('SELECTED REMEDY PROJECTS','kicker')
project('Remedy Design System 2.0 · Internal','Dec 2023 – Mar 2024')
bullet('<b>Partnered with engineering on a themeable design system</b> for web and React Native: shared foundations, responsive components, variants and layouts mapped to a developer-built theme constructor.')
bullet('Leadership reported <b>approximately 45% less development time at handoff</b> after rollout, enabling faster rebranding across projects.')
project('Caraway Health','Oct 2022 – Dec 2023')
compact('Connected US digital health platform: a student mobile app, a clinician/consultant desktop SaaS and an admin platform coordinating doctors, laboratories and care providers. All three product areas launched.')
bullet('Created service blueprints and shared UX foundations for sign-up, medical history, insurance, telehealth, chat, lab results and recommendations; the student app grew to <b>approximately 240 screens across 20+ flows</b>.')
bullet('Kept the three products consistent through major scope changes and <b>two rebrands in roughly 14 months</b>.')
flow.append(PageBreak())

# Page 3 - remaining projects and the rest
add('Selected Remedy projects · continued','header');rule()
project('She Matters','Jan 2024 – Sep 2024')
compact('Owned concept-to-testing design for maternal-health support around preeclampsia; mapped emergency-assistance journeys and designed the <b>companion Apple Watch app</b>, testing three severity-scale layouts with the developer.')
project('ThePause','May 2024 – Oct 2024')
compact('Replaced a repetitive daily checklist with swipeable symptom cards, which became <b>one of the app’s most-used features</b>. Usability testing of the redesigned health-data collection showed a <b>30% relative improvement in task accuracy</b>.')
project('Between Health','Sep 2024 – Oct 2024')
compact('Prioritised an extensive feature list into a <b>focused, mobile-first MVP in a few weeks</b>: separate journeys for families and doulas, matching, profiles, contracts and payment settings, with a reusable design library.')
section('Earlier experience')
compact('<b>Seven · UI Designer (2021, 6 months):</b> Structured Figma files, components and design styles for healthcare SaaS; created clickable prototypes.')
compact('<b>Freelance · Web Design &amp; Development (2021):</b> Researched, designed and built websites with WordPress, Tilda, Wix and Webflow; connected Google Analytics.')
compact('<b>24Eastyard · Project Manager &amp; UX Designer (2019–2020):</b> Owned UX flows, wireframes and prototypes for Spark smart parking (UAE) and Mraity beauty services (Egypt and Jordan); managed client communication, planning and estimates.')
compact('<b>Business Analyst · Various companies (2010–2020):</b> Analysed business processes, organised workflows and document flow, and customised accounting and office software.')
section('Tools & technology')
compact('<b>Product &amp; research:</b> Figma, FigJam, Miro, Jira, Trello, Hotjar, Mixpanel, Google Analytics, Amplitude, RevenueCat, SurveyMonkey.')
compact('<b>Design engineering &amp; web:</b> GitHub, Git, VS Code, HTML/CSS, React/Next.js, WordPress, Elementor, Webflow, Wix, Tilda, Lottie.')
compact('<b>AI:</b> Claude, Claude Code, ChatGPT, Cursor, Lovable, Midjourney, Higgsfield, Kling; AI-assisted prototyping, design-to-code and AI video generation.')
section('Education & certifications')
compact('<b>Yuriy Fedkovych Chernivtsi National University</b>  ·  MA in Economics  ·  Specialisation: Accounting')
compact('<b>Beetroot Academy</b>  ·  UI/UX Design course (2021)')
compact('<b>FreeCodeCamp</b>  ·  HTML, CSS, JavaScript (2017)')
compact('<b>Analytics certifications (2026):</b> Google Analytics · Amplitude Practitioner – Acquisition · Mixpanel Fundamentals · Hotjar Certification (Contentsquare).')

doc=SimpleDocTemplate(FILE,pagesize=A4,rightMargin=14*mm,leftMargin=14*mm,topMargin=15*mm,bottomMargin=21*mm,title='Olesya Levytska - Senior Product Designer CV',author='Olesya Levytska')
doc.build(flow,onFirstPage=frame,onLaterPages=frame)
D=fitz.open(FILE)
print('PDF',FILE,'PAGES',len(D),'SIZE',os.stat(FILE).st_size)
if len(D) != 3:
 raise RuntimeError(f'Expected exactly 3 pages; found {len(D)}')
for p in D:
 spans=[s for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans']]
 ys=[(s['bbox'][1],s['bbox'][3],s['text']) for s in spans]
 print(' PAGE',p.number+1, 'TEXT',len(p.get_text()),'BOTTOM CONTENT',max([a[1] for a in ys if a[1]<810],default=0),'TOP',min([a[0] for a in ys],default=0),'LASTTEXT',p.get_text()[-160:].replace('\n',' | '))
