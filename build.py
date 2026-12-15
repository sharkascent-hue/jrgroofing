#!/usr/bin/env python3
"""Builds the JRG Roofing static site into this folder.  Run:  python3 build.py
All copy is taken from www.jrgroofing.ie.  Edit the data below and re-run."""
import html, json, os, re
from content_areas import AREAS as AREA, ORDER as AREA_ORDER, SVC_LP, LP_COUNTIES, KILDARE_TOWNS, WEST_DUBLIN

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://www.jrgroofing.ie/'
V = '12'
HERO_TAG = '<p class="m-tag">Roofers based in Naas, serving Kildare, Dublin, Laois &amp; Wicklow</p>'
RATING, REVIEWS, GUARANTEE = '4.8', '28', '10-year guarantee'
# 3 real Google review quotes: (quote, first name, town). Leave empty until JRG supplies them – never invent.
TESTIMONIALS = [
 ('James and team done a great job, very thorough, talks you through works to be carried out plus photos and videos of initial damage and repairs. Gives you great confidence!', 'Mike K.', 'Google review'),
 ('James from JRG roofing cleaned gutters at back of house. Very efficient and professional service, also advised of a broken tile that wasnt aware of. Would highly recommend', 'Mary C.', 'Google review'),
 ('Very efficient, tidy and professional. Highly recommended. Easy lads to deal with', 'Fionn E.', 'Google review')]
EXPERIENCE = 'Over 20 years’ experience'
GREVIEWS = 'https://maps.app.goo.gl/XJyvudPr72qR9xpT7'
TEL, TEL_H = '+353852222047', '085 222 2047'
MAIL = 'info@jrgroofing.ie'
WA = 'https://wa.me/353852222047?text=Hi%20JRG%20Roofing%2C%20I%E2%80%99d%20like%20a%20free%20quote.'
AREAS = 'Kildare, Dublin, Laois and Wicklow'

# gallery image sizes (full w,h / thumb w,h) come from the image files themselves
from struct import unpack
def webp_size(p):
    b = open(p, 'rb').read(40)
    if b[12:16] == b'VP8 ':
        w, h = unpack('<HH', b[26:30]); return w & 0x3fff, h & 0x3fff
    if b[12:16] == b'VP8L':
        n = unpack('<I', b[21:25])[0]; return (n & 0x3fff) + 1, ((n >> 14) & 0x3fff) + 1
    return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
def size(name, thumb=False):
    return webp_size(os.path.join(HERE, 'assets/img', 't' if thumb else '', name + '.webp'))

e = html.escape

# ---------------------------------------------------------------- icons
def ic(path, cls=''):
    return f'<svg class="i {cls}" viewBox="0 0 24 24" aria-hidden="true">{path}</svg>'
PHONE = ic('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>')
WAI = ic('<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.8 14.1c-.2.7-1.4 1.3-1.9 1.4-.5.1-1.1.1-1.8-.1-.4-.1-1-.3-1.7-.6-2.9-1.3-4.8-4.2-5-4.4-.1-.2-1.2-1.6-1.2-3s.8-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4-.1.7.6l1 2.3c.1.2.1.4 0 .6l-.4.6-.5.6c-.2.2-.4.4-.2.7.2.4 1 1.6 2.1 2.5 1.4 1.2 2.5 1.6 2.9 1.8.3.1.6.1.8-.1l.9-1.1c.2-.3.5-.3.8-.2l2.2 1.1c.3.2.6.3.6.4.1.2.1.8-.1 1.5z"/>', 'f')
MAILI = ic('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>')
PIN = ic('<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>')
CHECK = ic('<path d="M20 6 9 17l-5-5"/>')
ARR = ic('<path d="M5 12h14M13 6l6 6-6 6"/>', 'arr')
ARR0 = ic('<path d="M5 12h14M13 6l6 6-6 6"/>')
DOWN = ic('<path d="m6 9 6 6 6-6"/>')
SHIELD = ic('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>')
CLOCK = ic('<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>')
DOC = ic('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/>')
HOME = ic('<path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z"/>')
SPARK = ic('<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/>')

# ---------------------------------------------------------------- content
SERVICES = [  # slug, nav label, card blurb
 ('roofing', 'Roofing', ''),
 ('new-roofs', 'New Roofs', 'New roofs designed and installed in slate, tile and flat roof systems – strong, weatherproof and built to last.'),
 ('roof-repairs', 'Roof Repairs', 'All kinds of roof repairs, from minor leaks to full restorations, fixed properly with durable materials.'),
 ('emergency-roof-repair', 'Emergency Roof Repair', 'A fast, dependable 24/7 service to stop leaks, secure damage and protect your home.'),
 ('fascia-soffits-gutters', 'Fascia, Soffits & Gutters', 'Installation, repairs and maintenance using durable uPVC fascia boards and soffits.'),
 ('roof-gutter-repair', 'Roof Gutter Repair', 'From small leaks to full guttering replacement – secure, aligned and watertight.'),
 ('velux-windows', 'Velux Windows', 'Velux roof windows, flat roof windows and electric models installed and repaired.'),
 ('chimneys', 'Chimneys', 'Chimney inspections, repointing, flashing repairs, new caps and complete rebuilds.'),
 ('insulation', 'Insulation', 'Attic insulation upgrades and replacements that keep heat in and energy bills down.'),
 ('valley-repairs', 'Valley Repairs', 'Damaged roof valleys repaired and replaced quickly to stop leaks before they spread.'),
 ('flat-roofs', 'Flat Roofs', 'Flat roofs on extensions, garages and dormers repaired or replaced, and new flat roofs built to last.'),
]
LABEL = {s: l for s, l, _ in SERVICES}
NAV1 = ['roofing', 'new-roofs', 'roof-repairs', 'emergency-roof-repair', 'flat-roofs', 'valley-repairs']
NAV2 = ['fascia-soffits-gutters', 'roof-gutter-repair', 'velux-windows', 'chimneys', 'insulation']

GENERAL_FAQ = [
 ('How long do most roof repairs take?', 'Most small repairs are done in a day. We’ll always let you know the timeline before starting.'),
 ('Do you fix both flat and pitched roofs?', 'Yes, our team handles all types, slate, tile, and flat roofs across Kildare, Dublin and beyond.'),
 ('Are your roofing contractors insured?', 'Yes, fully insured and safety-trained for every job we take on.'),
 ('Do you offer emergency roof repairs?', 'We do. Our team provides fast emergency repairs across Dublin, Kildare, Wicklow and Laois.'),
 ('What areas do you cover?', 'We work across Dublin, Kildare, Wicklow and Laois, offering complete roof repairs and replacements.'),
]

PAGES = {
'roofing': dict(
 title='Roofing | JRG Roofing | Kildare',
 desc='Trusted roofer Dublin, Kildare, Laois & Wicklow. JRG Roofing provides expert roof repairs, replacements & maintenance. Contact us for Dublin roofing services.',
 h1='Roofing', alt='A JRG Roofing roofer fitting battens on a pitched roof',
 lead='Need roof repairs in Kildare, Dublin and beyond? Call JRG Roofing today for your free quote.',
 h2='Trusted Roofing for <em>Homes and Businesses</em>',
 intro=['We take pride in solid, reliable work that stands up to Irish weather. From roof repairs to full replacements, our team brings skill and care to every job. We’ve worked across Dublin, Kildare, Wicklow and Laois for over 20 years, earning trust through honest service and lasting results. Every project gets our full attention, no shortcuts, no hidden costs.',
        'Our roofers are hands-on, experienced and easy to talk to. We focus on clean work, fair pricing, and roofs built to last. When you call us, you get real advice from local roofers who know their trade.'],
 mid='Looking for trusted roofing contractors Dublin and Wicklow homeowners recommend? Get in touch now.',
 list_h='What We <em>Do Best</em>', list_p='Our services include:',
 items=['Roof Tile Repairs', 'Pitched Roof Repairs', 'Roof Leak Repairs', 'Aesthetic Roof Repairs', 'Water Damage Repairs', 'Roof Maintenance Services', 'Roof Slate Repairs', 'Flat Roof Repairs', 'Full Roof Replacements', 'Roof Damage Assessments', 'Gutter Repairs'],
 blocks=[('Roofing Services You Can Rely On', ['We handle everything from minor leaks to complete roof rebuilds. Our team is known for dependable, high-quality roofing work. We use durable materials and clear communication from start to finish.', 'Whether it’s a small repair or a full installation, we’ll guide you through every step. That’s why homeowners and businesses keep coming back to one of the most trusted roofing companies Dublin has to offer.']),
         ('Why Homeowners Choose JRG Roofing', ['People call us because we do things right the first time. Our Dublin roofing services are built on experience, reliability, and straightforward pricing. We’re not about quick fixes, we build roofs that last. Every repair is approached with the same care we’d give our own homes. That’s how we’ve become a go-to roofer Kildare and Dublin customers recommend. Honest work, clear communication, and solid results.'])],
 end_h='Flat roof repairs, leaks or a full replacement?', end_p='JRG Roofing has you covered. Call us today.',
 faq_h='Roofing FAQ', faq=GENERAL_FAQ),
'new-roofs': dict(
 title='New Roofs | JRG Roofing | Kildare',
 desc='Professional new roofs by JRG Roofing in Dublin, Kildare, Wicklow, and Laois. Expert roofing contractors you can trust. Contact us today for a quote.',
 h1='New Roofs', alt='A roofer laying new roof slates',
 lead='Thinking about a new roof? Call JRG Roofing today for a free quote.',
 h2='Quality New Roofs <em>Built to Last</em>',
 intro=['A new roof is one of the biggest investments you can make in your home, so it needs to be done right. We design and install new roofs across Dublin, Kildare, Wicklow, and Laois with care, precision, and pride. Our roofing contractors handle everything from planning and materials to full installation.',
        'We work with slate, tile, and flat roof systems, ensuring each one is strong, weatherproof, and built to last. You’ll get honest advice and clear timelines before any work begins. Every new roof is fitted by skilled roofers who treat your home as their own. We focus on clean lines, proper ventilation, and lasting protection. When you choose us, you’re choosing a team that values craftsmanship and reliability above all.'],
 mid='Upgrade your home with a durable new roof — book your consultation now.',
 list_h='New Roof Services <em>We Provide</em>', list_p='',
 items=['New Roof Installation', 'Slate and Tile Roof Fitting', 'Flat Roof Construction', 'Roof Replacement and Re-roofing', 'Roof Inspections and Maintenance'],
 blocks=[('Expert Roofing Contractors You Can Rely On', ['Our roofing contractors in Dublin and Kildare have over 20 years of experience fitting new roofs on homes of all styles. We make sure every detail is right, from the underlay to the finishing ridge. Quality materials and skilled work mean fewer future issues and better insulation. We handle everything on-site, so you can relax knowing your roof is in safe hands. From start to finish, our goal is a roof that protects your home and looks great doing it.']),
         ('Built for Strength, Style, and Longevity', ['Every roof we install is built to handle Ireland’s weather. We use proven methods and materials that last for decades, not just years. Our team pays close attention to structure, ventilation, and finish so you get a roof that performs as well as it looks. From family homes and extensions to a new build, we’ll tailor the design to suit. With JRG Roofing, you can trust that every roof stands strong, year after year.'])],
 end_h='Contact our roofing contractors for expert advice on your new roof.', end_p='',
 faq_h='New Roofs FAQ', faq=GENERAL_FAQ),
'roof-repairs': dict(
 title='Roof Repairs | JRG Roofing | Kildare',
 desc='Expert roof repairs Dublin, Kildare, Laois & Wicklow. Skilled roofers for tile, leak, and slate repairs. Contact JRG Roofing today for trusted service.',
 h1='Roof Repairs', alt='A roofer replacing slates during a roof repair',
 lead='For fast and reliable roof repairs, contact JRG Roofing — your local roofing specialists.',
 h2='Reliable Roof Repairs <em>That Last</em>',
 intro=['We handle all kinds of roof repairs, from minor leaks to full restorations. Our team has over 20 years of experience across Dublin, Kildare, Laois and Wicklow, bringing care and attention to every project. When you call us, you get a roofer who shows up on time, explains things clearly, and fixes your roof properly.',
        'We’ve built our name on honest work and lasting results. Roof repairs Dublin homeowners rely on aren’t just about patching problems; they’re about prevention, too. We’ll inspect, advise, and repair using durable materials that stand up to Irish weather. If you need skilled roofers in Wicklow or roofers in Laois you can depend on, we’re ready to help.'],
 mid='Looking for roofers Wicklow or Laois homeowners trust? Get in touch with JRG Roofing now.',
 list_h='Offering Professional <em>Roof Repair Services</em>', list_p='',
 items=['Roof Tile Repairs', 'Pitched Roof Repairs', 'Roof Leak Repairs', 'Aesthetic Roof Repairs', 'Water Damage Repairs', 'Roof Maintenance Services', 'Roof Slate Repairs', 'Flat Roof Repairs', 'Full Roof Replacements', 'Roof Damage Assessments', 'Gutter Repairs', 'Valley Repairs'],
 blocks=[('Roof Repairs Done Right', ['From cracked tiles to damaged flashing, our team has seen it all. We approach every job carefully, making sure the problem’s fully fixed the first time. We handle each project with pride. Roof problems often come at the worst times, so we keep our service quick, tidy, and straightforward. No fuss, just reliable repairs you can count on.']),
         ('Why Choose JRG Roofing', ['We’re known for honest quotes, clear communication, and dependable workmanship. Our team provides quality roof repairs Laois and Wicklow residents count on year-round. We use trusted materials and keep disruption to a minimum.', 'With us, you’ll always get straight answers and solid work, no cutting corners. Roof repairs are about trust, and that’s something we take seriously.'])],
 end_h='Need roof repairs in Kildare, Dublin, Laois or Wicklow?', end_p='Call JRG Roofing today for your free quote.',
 faq_h='Roof Repairs FAQ', faq=GENERAL_FAQ),
'emergency-roof-repair': dict(
 title='Emergency Roof Repair | JRG Roofing | Kildare',
 desc='Fast emergency roof repair Dublin, Kildare, Laois & Wicklow. 24/7 roofers for leaks, storm or fire damage. Call JRG Roofing for urgent help now.',
 h1='Emergency Roof Repair', alt='A roofer in safety gear replacing roof tiles',
 lead='When your roof gives in, timing matters. Our roofers work around the clock across Dublin, Kildare, Laois and Wicklow.',
 h2='24/7 Emergency Roof Repairs <em>You Can Rely On</em>',
 intro=['When your roof gives in, timing matters. At JRG Roofing, we offer a fast and dependable emergency roof repair service across Dublin, Kildare, Laois, and Wicklow. Our experienced team acts quickly to stop leaks, secure damage, and protect your home.',
        'We know how stressful roof emergencies can be. That’s why our roofers work around the clock, restoring safety and peace of mind. From fire damage to missing tiles, we’ve handled it all. When you call us, help is already on the way.'],
 mid='Looking for roofers Wicklow or Laois homeowners trust? Get in touch with JRG Roofing now.',
 list_h='Our Emergency Roof Repair <em>Services Include</em>', list_p='',
 items=['Full and Ripped Felt Repair', 'Missing Slates', 'Roof Waterproofing', 'Fire Damage Repair and Disposal', 'Gutter Replacement', 'Flat Roof Asphalt Repair', 'Chimney Repointing', 'Tile Replacement', 'Roof Leak Repair', 'Criminal Damage Repair', 'Gutter Repair', 'Flat Roof Membrane Repair', 'Felt Roof Repair'],
 blocks=[('Fast Action, Reliable Results', ['We respond quickly to stop the damage getting worse. We arrive fully equipped to handle leaks, storm damage, and fallen debris.', 'Each repair is done carefully but efficiently, using quality materials built to last. With JRG Roofing, you can trust that your emergency roof repairs in Dublin or Kildare will be completed with care and precision.']),
         ('Why Choose JRG Roofing in an Emergency', ['We’re fast, prepared, and fully insured. Our team has the skills and equipment to fix all kinds of roofing emergencies. From heavy storms to structural damage, we act fast to protect your property. Homeowners across Kildare and Wicklow trust us for prompt, dependable work. Roof emergencies don’t wait, and neither do we.'])],
 end_h='Need roof repairs in Kildare, Dublin, Laois or Wicklow?', end_p='Call JRG Roofing today for your free quote.',
 faq_h='Emergency Roof Repair FAQ', faq=[
  ('Do you offer emergency roof repair near me?', 'Yes, we cover Dublin, Kildare, Laois, and Wicklow for all urgent roof repair needs near you.'),
  ('How quickly can you respond?', 'We provide 24/7 service and aim to be on-site within hours of your call.'),
  ('Can you handle storm and fire damage?', 'Yes, we’re experienced in all types of emergency roofing work, including fire and storm repairs.'),
  ('Are temporary fixes available?', 'Absolutely, we’ll make your roof watertight first, then return for permanent repairs.'),
  ('What if my roof is too damaged?', 'We’ll assess the situation and give honest advice, from repair to full replacement if needed.')]),
'fascia-soffits-gutters': dict(
 title='Fascia, Soffits & Gutters | JRG Roofing | Kildare',
 desc='Expert fascia & soffits installation, repairs & cleaning. JRG Roofing offers uPVC fascia boards & guttering services across Dublin, Kildare, Laois & Wicklow.',
 h1='Fascia, Soffits <em>&amp; Gutters</em>', alt='New uPVC soffit and fascia fitted along a roofline',
 lead='Need soffit and fascia installation? Call JRG Roofing today for a free quote.',
 h2='Fascia, Soffits &amp; Gutters <em>You Can Trust</em>',
 intro=['Your fascia, soffits, and gutters quietly protect your home every day. At JRG Roofing, we keep them in top shape with installation, repairs, and maintenance across Dublin, Kildare, Laois and Wicklow.',
        'We use durable uPVC fascia boards and soffits that last through years of rain and wind. Our team ensures proper fitting and clean finishes on every job. From guttering and fascia upgrades to full replacements, we’ve got the experience to get it done right.'],
 mid='Looking for uPVC fascia and soffit experts? Get in touch with JRG Roofing today.',
 list_h='Providing Reliable Gutter, <em>Soffit &amp; Fascia Services</em>', list_p='',
 items=['Gutter Repairs & Replacements', 'Gutter Maintenance', 'Fascia & Soffit Installation', 'Fascia & Soffit Maintenance', 'Gutter Damage Assessments', 'Gutter Cleaning', 'Fascia & Soffit Repairs'],
 list_note='We use quality materials and expert fitting to ensure long-lasting protection for your roof and walls.',
 blocks=[('Why Your Fascia & Soffits Matter', ['Strong fascia and soffits protect your roofline and help your home breathe properly. They also give your home a clean, finished look. Our team handles everything from minor soffit and fascia repairs to full uPVC fascia and soffit installation. We work neatly, efficiently, and always clean up after ourselves.']),
         ('Why Choose JRG Roofing for Roofline Work', ['We offer complete guttering and fascia solutions under one roof. From uPVC fascia and soffit upgrades to gutter cleaning and repair, we take care of every detail. Our team is known for reliability, fair pricing, and clean workmanship. We’re proud to be trusted by homeowners across Kildare, Dublin, Laois and Wicklow.'])],
 end_h='Need gutters, fascia or soffits sorted?', end_p='We cover Kildare, Dublin, Laois and Wicklow. Contact JRG Roofing now.',
 faq_h='Fascia, Soffits & Gutters FAQ', faq=[
  ('Do you offer gutter and fascia repair near me?', 'Yes, we cover Kildare, Dublin, Laois and Wicklow for gutter and fascia work.'),
  ('What materials do you use for fascia and soffits?', 'We mostly use durable uPVC fascia boards and soffits for long-lasting protection and easy upkeep.'),
  ('How often should gutters be cleaned?', 'At least once or twice a year, especially after heavy rain or during autumn.'),
  ('Can you replace damaged fascia boards?', 'Yes, we can remove old boards and fit new uPVC fascia and soffits for a clean, updated look.'),
  ('Do you repair leaking gutters?', 'We do. From minor gutter leaks to full replacements, our team handles it all efficiently.')]),
'roof-gutter-repair': dict(
 title='Roof Gutter Repair | JRG Roofing | Kildare',
 desc='Expert roof gutter repair and guttering replacement. JRG Roofing offers roof and gutter repair, gutter fixing, and rain gutter replacement across Kildare, Dublin, Laois and Wicklow.',
 h1='Roof Gutter Repair', alt='Close-up of a roof gutter beneath roof tiles',
 lead='Need expert roof gutter repair? Call JRG Roofing today for a free inspection.',
 h2='Roof Gutter Repairs <em>You Can Count On</em>',
 intro=['At JRG Roofing, we keep roofs and gutters working together the way they should. Over time, gutters get blocked, sag, or leak, and when that happens, your roof can suffer too. Our team handles all kinds of roof gutter repair jobs, from small leaks to full guttering replacement. We work cleanly, efficiently, and with care for your home.',
        'A solid gutter system protects your walls and foundations from long-term damage. We’ll inspect your setup, spot the issues, and get everything flowing again. From simple gutter fixing to full roof and gutter repair, our team delivers reliable work every time. For roofing and gutters that last through heavy Irish rain, you can trust JRG Roofing.'],
 mid='Looking for gutter fixing or full guttering replacement? Get in touch with our team now.',
 list_h='Our Full Range of <em>Guttering Services</em>', list_p='',
 items=['Roof Gutter Repair', 'Guttering Replacement', 'Roof and Gutter Repair', 'Gutter Fixing', 'Roofing and Gutters', 'Rain Gutter Replacement'],
 list_note='We handle all types of systems, using long-lasting materials and neat finishes to keep your home protected.',
 blocks=[('Dependable Roof and Gutter Repair Services', ['We cover everything from leak repairs to full rain gutter replacement. Our roofers make sure your gutters are secure, aligned, and watertight. Using durable materials, we guarantee lasting protection for your roofline. We also check for roof edge damage, ensuring both systems work together properly. When you call JRG Roofing, you get roof and gutter repair that’s done once and done right.']),
         ('Why Homeowners Choose JRG Roofing', ['People trust us because we focus on reliability, not quick fixes. Our roof gutter repair work lasts through years of wind and rain. We keep prices fair, explain things clearly, and clean up before we leave. If you’re looking for proper guttering replacement or roof and gutter repair, our local team is ready to help. We take pride in work that keeps homes safe and dry.'])],
 end_h='Roof and gutter repair, done right.', end_p='Contact JRG Roofing today for a free quote.',
 faq_h='Roof Gutter Repair FAQ', faq=[
  ('Do you offer gutter repair near me?', 'Yes, we provide roof gutter repair and gutter replacement across Dublin, Kildare, Laois and Wicklow.'),
  ('How do I know if my gutters need repair?', 'Look for sagging, leaks, or water running down walls, signs your gutters aren’t draining properly.'),
  ('Can you replace old metal gutters?', 'Absolutely. We replace old systems with modern, weather-resistant materials.'),
  ('Do you handle both roofing and gutters?', 'Yes, we repair roof and gutter systems together to prevent future issues.'),
  ('How long does a gutter replacement take?', 'Most jobs are completed within a day, depending on your home’s size and setup.')]),
'velux-windows': dict(
 title='Velux Windows | JRG Roofing | Kildare',
 desc='JRG Roofing installs and repairs Velux windows in Dublin and Kildare. From electric Velux windows to flat roof designs, call for expert fitting today.',
 h1='Velux Windows', alt='A Velux roof window seen from inside a room',
 lead='Bring natural light into your home — call JRG Roofing for Velux installation.',
 h2='Brighten Your Home with <em>Quality Velux Windows</em>',
 intro=['Velux windows are the perfect way to add light and style to your home. At JRG Roofing, we handle everything from installation to Velux repairs Dublin customers rely on. Our team fits Velux roof windows and Velux flat roof windows that blend beautifully into any home. We supply electric Velux windows for those who want easy operation and modern comfort.',
        'Every fitting is watertight, energy-efficient, and built to last. We’ve been installing Velux windows for over 20 years, and we also carry out quick Velux window repairs. Whatever you need, we’ll make sure your roof light looks and performs perfectly.'],
 mid='Need Velux window repairs in Kildare, Dublin and beyond? Contact our team today.',
 list_h='Our Range of <em>Velux Window Services</em>', list_p='',
 items=['Velux roof window installation and repairs', 'Velux flat roof windows', 'Electric Velux windows'],
 list_note='We fit and repair Velux and Fakro roof windows, with the right flashing kit for slate or tile roofs.',
 blocks=[('Expert Velux Window Installation and Repair', ['Our specialists handle every aspect of installation and maintenance. From new Velux fittings to resealing and glass replacement, we’ve got it covered. Each window is fitted securely with attention to insulation and weatherproofing. We can also upgrade older units for better light and airflow. You’ll notice the difference immediately: warmer rooms and brighter spaces.']),
         ('Why Choose JRG Roofing for Velux Fittings', ['We focus on getting every detail right, from placement to sealing. Our goal is to make your new windows look like they’ve always been part of your home. We use only genuine Velux parts for durability and safety. With expert installation and honest pricing, you’ll get the quality you expect without stress. Trust JRG Roofing for light-filled, lasting results.'])],
 end_h='Get a free quote on Velux windows from JRG Roofing.', end_p='Roof windows, flat roof windows and electric models, installed and repaired.',
 faq_h='Velux Windows FAQ', faq=[
  ('Do you fit Velux windows near me?', 'Yes, we install and repair Velux windows across Kildare, Dublin, Laois and Wicklow.'),
  ('Can you repair leaking Velux windows?', 'Absolutely. We reseal, replace, or repair Velux windows to stop leaks fast.'),
  ('What types of Velux windows do you install?', 'We fit standard, flat roof, and electric Velux models.'),
  ('How long does a Velux installation take?', 'Most fittings take less than a day depending on roof access.'),
  ('Are Velux windows energy-efficient?', 'Yes, modern Velux windows are highly efficient and reduce heat loss.')]),
'chimneys': dict(
 title='Chimneys | JRG Roofing | Kildare',
 desc='Professional chimney repair Dublin. JRG Roofing offers chimney inspection, chimney flashing repair, chimney cap fitting, and full chimney maintenance.',
 h1='Chimneys', alt='A chimney on a tiled roof against a blue sky',
 lead='Need a chimney inspection? Contact JRG Roofing today.',
 h2='Chimney Repair and Maintenance <em>Done Right</em>',
 intro=['Chimneys need attention just like the rest of your roof. Over time, cracks, leaks, and loose flashing can lead to serious problems if ignored. At JRG Roofing, we carry out full chimney inspections and repairs across Kildare, Dublin, Laois and Wicklow. From chimney caps to complete rebuilds, we make sure your structure is safe and weatherproof.',
        'Every chimney repair Dublin homeowners need is handled with care and precision. We deal with water damage, repointing, and flashing issues to stop leaks at the source. Our team works efficiently to keep disruption low and quality high. When you call JRG Roofing, you get reliable workmanship every time.'],
 mid='Call now to schedule your chimney repair with our local experts.',
 list_h='Chimney Services <em>You Can Rely On</em>', list_p='',
 items=['Chimneys Dublin', 'Chimney Inspection', 'Chimney Cap', 'Chimney Repair', 'Chimney Repair Dublin', 'Chimney Flashing Repair'],
 blocks=[('Complete Chimney Repair and Installation Services', ['Our roofing specialists manage everything from chimney flashing repair to new installations. Each project starts with a full inspection to find the root of any damage. We replace cracked bricks, reseal joints, and install new chimney caps for better protection. Our team also handles full rebuilds for older or unstable chimneys. Whatever your chimney needs, we have the tools and experience to make it safe again.']),
         ('Keeping Your Home Safe and Dry', ['Your chimney plays a key role in ventilation and roof protection. Damaged flashing or missing mortar can cause leaks that spread quickly. We use high-quality sealants and materials designed to last. With JRG Roofing, you get more than just a quick fix; you get long-term peace of mind. Every repair is done safely, neatly, and built to endure.'])],
 end_h='Keep your home safe: book a chimney check.', end_p='Call JRG Roofing for a free quote.',
 faq_h='Chimneys FAQ', faq=[
  ('Do you offer chimney repair near me?', 'Yes, we provide full chimney repair and maintenance across Kildare, Dublin, Laois and Wicklow.'),
  ('How do I know if my chimney needs repair?', 'Signs include cracked mortar, leaks, or a leaning structure, we can inspect and advise.'),
  ('Can you replace a chimney cap?', 'Absolutely. We install and replace chimney caps to improve ventilation and prevent water damage.'),
  ('Do you repair flashing around the chimney?', 'Yes, chimney flashing repair is one of our most common services.'),
  ('Are chimney inspections necessary every year?', 'It’s a good idea. Regular inspections help catch small problems before they become costly.')]),
'insulation': dict(
 title='Insulation | JRG Roofing | Kildare',
 desc='Professional attic insulation by JRG Roofing in Dublin, Kildare, Laois and Wicklow. Improve warmth, reduce energy bills, contact us today.',
 h1='Insulation', alt='An installer fitting attic insulation between roof joists',
 lead='Call JRG Roofing today to upgrade your attic insulation.',
 h2='Keep Heat In and Costs Down <em>with Attic Insulation</em>',
 intro=['We know that good insulation makes all the difference. Proper attic insulation keeps your home warmer in winter and cooler in summer. Our team handles insulation work across Kildare, Dublin, Laois and Wicklow, using materials built to last. We focus on efficiency, clean installs, tidy work, and no wasted energy.',
        'Every attic insulation Dublin homeowners rely on starts with an inspection so we can recommend what suits your home best. From upgrades to full replacements, we’ll make sure your home feels comfortable all year round. We’ve worked on all types of properties, so no roof space is too awkward. When you hire us, you’ll notice the difference in both comfort and your heating bills.'],
 mid='Save on heating bills — book an insulation check with our experts.',
 list_h='Insulation Services <em>We Provide</em>', list_p='We offer a full range of attic insulation services to suit every home and budget. Our team handles attic insulation in Dublin, Kildare, Laois and Wicklow, using reliable materials that hold warmth and cut down on energy waste. We work on everything from small attic upgrades to full insulation replacements. Each job is priced fairly, with clear attic insulation cost estimates before we start. Whatever the size of your space, we’ll make sure it’s properly sealed and energy-efficient.',
 items=[],
 blocks=[('Trusted Experts for Attic Insulation', ['Our installers provide reliable insulation services that save you money over time. We use safe, high-quality materials designed to perform well in Irish homes. Attic insulation Kildare and Wicklow customers get from us is always fitted carefully, without gaps or shortcuts. Each project improves heat retention and cuts down on drafts. We treat every job as if it were our own home.']),
         ('Why Choose JRG Roofing for Insulation Work', ['We combine experience with attention to detail. Every project starts with clear advice and finishes with lasting results. You’ll get an honest quote, tidy workmanship, and strong insulation that does its job for years. Our team is punctual, respectful, and efficient. We don’t cut corners — we seal them.'])],
 end_h='Attic insulation in Kildare, Dublin, Laois or Wicklow.', end_p='Get your free quote now.',
 faq_h='Insulation FAQ', faq=[
  ('Do you offer attic insulation near me?', 'Yes, we work across Kildare, Dublin, Laois and Wicklow.'),
  ('How long does attic insulation last?', 'Most insulation lasts 20–30 years with little maintenance.'),
  ('Is it worth upgrading my insulation?', 'Definitely, better insulation reduces energy loss and improves comfort.'),
  ('Can you remove old or damaged insulation?', 'Yes, we safely remove old materials before installing new insulation.'),
  ('What’s the average attic insulation cost?', 'Costs vary by size and material — we provide free, no-obligation quotes.')]),
'flat-roofs': dict(
 title='Flat Roofs | Flat Roof Repairs & New Flat Roofs | JRG Roofing | Kildare',
 desc='Flat roof repairs, replacements and new flat roofs on extensions, garages and dormers. JRG Roofing, based in Naas, covering Kildare, Dublin, Laois & Wicklow. Free quotes.',
 h1='Flat <em>Roofs</em>', alt='Roofer working on a roof for JRG Roofing',
 lead='Leaking flat roof on your extension, garage or dormer? JRG Roofing repairs and replaces flat roofs across Kildare, Dublin, Laois and Wicklow.',
 h2='Flat roof repairs and <em>replacements</em>',
 intro=['Flat roofs on extensions, garages and dormers are one of the most common sources of leaks. Water sits on the surface, coverings crack and blister with age, and the joints around flashings, upstands and roof lights open up.',
        'We find where the water is getting in and fix it properly. If a flat roof is past repairing, we strip it back and build a new one that is properly fixed down and finished at the edges, so it stays watertight for years.'],
 mid='Not sure whether it needs a repair or a new roof? We’ll take a proper look and tell you straight.',
 list_h='Flat roof services <em>we provide</em>', list_p='From a small leak to a complete new roof.',
 items=['Flat roof leak repairs', 'Repairs to cracked, blistered or worn coverings', 'Flat roofs on extensions, garages and dormers', 'Full flat roof replacement', 'New flat roofs', 'Flashings, upstands and edge trims', 'Roof lights and flat roof windows'],
 list_note='',
 blocks=[('Repair or replace?', ['A flat roof with a single split or a failed joint can usually be repaired. If the covering is worn out, the boards underneath have gone soft, or it has been patched many times, a new roof is better value.', 'We’ll show you what we find and explain the options before any work starts.']),
         ('Done properly, guaranteed', ['Most flat roof leaks come from poor detailing at the edges, walls and roof lights. We pay attention to those details so the roof stays dry.', 'All our work is fully insured and comes with our 10-year guarantee.'])],
 end_h='Leaking flat roof?', end_p='Call JRG Roofing for a free quote.',
 faq_h='Flat roofs FAQ',
 faq=[('Can you repair a leaking flat roof without replacing it?', 'Often, yes. If the leak is from a split, a failed joint or a flashing, we can repair it. If the covering is worn out, we’ll tell you honestly that replacement makes more sense.'),
      ('Do you do flat roofs on extensions and garages?', 'Yes – extensions, garages, dormers and porches.'),
      ('Do you give free quotes?', 'Yes. We take a proper look first so the quote is accurate and fair.'),
      ('What areas do you cover?', 'We’re based in Naas and cover Kildare, Dublin, Laois and Wicklow.')]),
'valley-repairs': dict(
 title='Valley Repairs | JRG Roofing | Kildare',
 desc='Expert roof valley repairs by JRG Roofing across Dublin, Kildare, Laois, and Wicklow. Fix leaks and prevent damage, call us today for fast service.',
 h1='Valley Repairs', alt='A roof valley between two tiled roof slopes',
 lead='Call JRG Roofing now for fast, reliable valley repairs.',
 h2='Dependable Valley Repairs <em>to Protect Your Roof</em>',
 intro=['Roof valleys are one of the most common places for leaks to start. At JRG Roofing, we repair and replace damaged valleys quickly and properly. Our team works across Dublin, Kildare, Wicklow, and Laois to stop leaks before they spread. We use quality materials that stand up to rain, frost, and heat.',
        'Each repair is carried out with precision to keep your roof watertight. From cracked lead to blocked valley channels, we’ve seen it all and fixed it all. We inspect, seal, and reinforce so you don’t face repeat problems. With us, your roof’s valleys get the care they need to last.'],
 mid='Stop roof leaks before they spread — book your valley repair today.',
 list_h='Roof Valley Services <em>We Provide</em>', list_p='',
 items=['Lead Valley Repairs', 'Tile and Slate Valley Replacements', 'Valley Leak Detection and Sealing', 'Repointing and Waterproofing', 'Full Valley Replacements'],
 blocks=[('Professional Roof Valley Repairs You Can Rely On', ['We handle all types of roof valley repairs, from small patches to full replacements. Our process starts with identifying where the damage begins, not just where it shows. We then repair or reline valleys with durable materials that match your existing roof. Our roofing contractors Wicklow and Laois clients rely on work carefully, keeping every detail clean and sealed. We’re fast, tidy, and focused on quality that lasts.']),
         ('Keeping Your Roof in Top Condition', ['Your roof valleys guide water off your roof safely. If they’re damaged, leaks can appear fast. Our team checks every joint, tile, and seam to make sure your roof works as it should. We use proven repair methods and strong materials that hold up over time. With JRG Roofing, you’ll get practical solutions and honest advice, no quick fixes, just proper repairs.'])],
 end_h='Protect your home from water damage.', end_p='Get a free valley inspection now.',
 faq_h='Roof Valley FAQ', faq=[
  ('Do you handle valley repairs near me?', 'Yes, we service Dublin, Kildare, Laois, Wicklow, and nearby regions.'),
  ('What causes valley leaks?', 'Usually cracks in the flashing or blocked channels that stop water flow.'),
  ('Can you match my existing roof tiles?', 'Absolutely. We source matching materials for a clean, consistent look.'),
  ('How long does a valley repair take?', 'Most jobs are completed within a day, depending on the damage.'),
  ('Do you offer emergency repairs for leaks?', 'Yes, our team is available for urgent roof leak repairs across all service areas.')]),
}

HOME_FAQ = [
 ('Do you check roofs before giving a quote?', 'Always. We take a proper look first so the quote we give is accurate and fair.'),
 ('How fast can you come out in an emergency?', 'Usually within a few hours, depending on where you are. We’re based in Naas and cover Kildare, Dublin, Laois and Wicklow.'),
 ('Do you handle older Velux windows?', 'Yes. We repair and replace every type including older and electric models.'),
 ('Can you fix or replace my gutters completely?', 'We do both. Sometimes a small repair is enough, other times full replacement makes more sense.'),
 ('Are your jobs insured?', 'Yes, all our work is fully insured and guaranteed.'),
]
GALLERY = ['jrg-roofing-work-%02d' % n for n in list(range(23, 53)) + list(range(1, 23))]
GALLERY_ALT = {f'jrg-roofing-work-{k:02d}': v for k, v in {
 1: 'Roof windows fitted in a slate roof', 2: 'Three roof windows set into a concrete tile roof',
 3: 'JRG Roofing team re-roofing the back of a semi-detached house from scaffolding', 4: 'Scaffolding up at the back of a house for roof work',
 5: 'Roofer on a re-roof with new breathable membrane and battens', 6: 'Two JRG Roofing roofers working on a house roof from scaffolding',
 7: 'New red breathable membrane and battens laid on a re-roof', 8: 'Finished roof on a semi-detached house with a chimney',
 9: 'Ridge work in progress on a tiled roof, with new battens and tools', 10: 'Concrete roof tiles stacked during a re-roof',
 11: 'Roof opened up during a repair, showing battens and insulation', 12: 'Concrete roof tiles over new membrane at the roof edge',
 13: 'Dry ridge system being fitted along a concrete tile roof', 14: 'Roofer fitting a ridge tile over a dry-fix ridge roll',
 15: 'New ridge batten being fitted on a tiled roof', 16: 'Ridge tile fixed over a dry ridge roll',
 17: 'Two JRG Roofing roofers fitting a dry ridge on a tiled roof', 18: 'Old concrete tiles and new membrane during a re-roof',
 19: 'Roofline and verge on a pebble-dashed house', 20: 'Re-fixed ridge tiles on a house roof with hills in the distance',
 21: 'Finished ridge line on a concrete tile roof', 22: 'New dry-fix ridge tiles on a concrete tile roof',
 23: 'JRG Roofing roofer cutting new battens around Velux roof windows on red breathable membrane',
 24: 'Two JRG Roofing roofers battening a re-roof around new Velux windows',
 25: 'New natural slate roof on a rear extension, seen from the scaffold', 26: 'Freshly laid slates on an extension roof, seen from above',
 27: 'JRG Roofing team replacing a flat roof over a bathroom extension', 28: 'Two JRG Roofing roofers in hi-vis rebuilding the flashing around a red-brick chimney',
 29: 'JRG Roofing roofer climbing to a chimney on a red-brick terrace', 30: 'Chimney stack with a new rendered cap and flue cowls',
 31: 'New rendered chimney cap, seen from the roof', 32: 'Re-pointed ridge and new coping on a Victorian slate roof',
 33: 'Ridge tiles re-pointed on a concrete tile roof', 34: 'Two JRG Roofing roofers fixing battens over new yellow breathable membrane',
 35: 'JRG Roofing roofer with a nail gun battening a re-roof', 36: 'New breathable membrane and battens on a re-roof, seen from the ridge',
 37: 'Old perished roofing felt and rotten battens found during a re-roof', 38: 'Roof stripped back to the trusses with new membrane going on',
 39: 'Roofer slating a rear extension roof', 40: 'Re-roofing a rear extension from a scaffold tower',
 41: 'Re-roof under way on a bungalow, with scaffolding on the gable', 42: 'Three roof windows in a new slate roof',
 43: 'Velux windows going in on a re-roof with new membrane and battens', 44: 'Slate roof with seven roof windows before JRG Roofing replaced it',
 45: 'Old slates being stripped off around roof windows', 46: 'Re-roof under way around roof windows, with scaffold and ladder',
 47: 'New membrane and battens on a lean-to extension roof', 48: 'Dry verge system with new white fascia and gutter',
 49: 'JRG Roofing roofers repairing a roof and gutter on a semi-detached house', 50: 'JRG Roofing van on site while a roofer works on the ridge',
 51: 'The JRG Roofing van – new roofs, flat roofs, dry verge, fascia, soffit, guttering and Velux windows',
 52: 'JRG Roofing van loaded with ladders and timber'}.items()}
HOME_PREV = ['jrg-roofing-work-%02d' % n for n in (23, 25, 28, 30, 27, 34, 44, 49)]
BRANDS = ['Velux', 'Fakro', 'IKO', 'Tegral', 'Alu-thermo']
def pics(*ns): return ['jrg-roofing-work-%02d' % n for n in ns]
SVC_GAL = {
 'roofing': pics(23, 25, 34, 36, 38, 26, 49, 28),
 'roof-repairs': pics(37, 33, 32, 49, 50, 27, 46, 20),
 'emergency-roof-repair': pics(37, 49, 50, 46, 27, 11),
 'new-roofs': pics(25, 26, 38, 34, 35, 36, 41, 24),
 'flat-roofs': pics(27, 47, 39, 40),
 'chimneys': pics(28, 30, 31, 29, 32, 18),
 'velux-windows': pics(44, 45, 24, 23, 43, 42, 46, 1),
 'roof-gutter-repair': pics(49, 48, 33, 19),
 'fascia-soffits-gutters': pics(48, 19, 49, 33),
 'valley-repairs': pics(38, 32, 33, 36),
}
VIDEO = lambda R: f'<video class="vid rv" src="{R}assets/video/jrg-re-roof.mp4" poster="{R}assets/video/jrg-re-roof.webp" autoplay muted loop playsinline preload="metadata" aria-label="Video of the JRG Roofing team re-roofing a terraced house"></video>'
def svc_gal(R, slug, where=''):
    if slug not in SVC_GAL: return ''
    vid = VIDEO(R) if slug in ('new-roofs', 'roofing') else ''
    return f'<section class="sec dark"><div class="wrap"><div class="sec-head rv"><p class="eyebrow">Recent jobs</p><h2 class="h2">{e(LABEL[slug])} <em>by our team{e(where)}</em></h2><p>Real photos from JRG Roofing jobs.</p></div>{vid}{gal(R, SVC_GAL[slug], "prev rv")}<div class="cta-row rv" style="justify-content:center"><a class="btn btn-ghost" href="{R}gallery/">Browse the full gallery {ARR}</a></div></div></section>\n'

# ---------------------------------------------------------------- shared chunks
def head(R, title, desc, path, ld=None, pre=''):
    url = (SITE + path).rstrip('/') if path else SITE
    ld = [BUSINESS] + (ld or [])
    return f'''<!doctype html>
<html lang="en-IE" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#050a18">
<meta property="og:type" content="website"><meta property="og:locale" content="en_IE"><meta property="og:site_name" content="JRG Roofing">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{R}assets/img/favicon.png"><link rel="apple-touch-icon" href="{R}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800;900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
{pre}<link rel="stylesheet" href="{R}assets/style.css?v={V}">
<script>document.documentElement.className=document.documentElement.className.replace('no-js','js')</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
'''

BUSINESS = {"@context": "https://schema.org", "@type": "RoofingContractor", "name": "JRG Roofing", "url": SITE,
            "image": SITE + "assets/img/og.jpg", "logo": SITE + "assets/img/logo.png", "telephone": "+353 85 222 2047", "email": MAIL,
            "address": {"@type": "PostalAddress", "addressLocality": "Naas", "addressRegion": "Kildare", "addressCountry": "IE"},
            "areaServed": ["Dublin", "Kildare", "Laois", "Wicklow"], "openingHours": "Mo-Su 00:00-23:59"}
def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def header(R, cur):
    def a(slug, label=None):
        c = ' aria-current="page"' if slug == cur else ''
        href = R + (slug + '/' if slug else '') or './'
        return f'<a href="{href}"{c}>{e(label or LABEL[slug])}</a>'
    d1 = ''.join(a(s) for s in NAV1); d2 = ''.join(a(s) for s in NAV2)
    return f'''<body><a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><div class="tb-l"><span><i class="pulse"></i>Available 24/7 for emergency roof repairs</span><span>{PIN} Based in Naas · Kildare · Dublin · Laois · Wicklow</span></div>
<div class="tb-r"><a href="mailto:{MAIL}">{MAILI}{MAIL}</a><a href="{WA}" target="_blank" rel="noopener">{WAI}WhatsApp: {TEL_H}</a><a href="tel:{TEL}">{PHONE}Call: {TEL_H}</a></div></div></div>
<header class="hdr" id="hdr"><div class="wrap">
<a class="logo" href="{R or './'}" aria-label="JRG Roofing home"><img src="{R}assets/img/logo-light.webp" width="710" height="375" alt="JRG Roofing"></a><a class="hdr-g" href="{GREVIEWS}" target="_blank" rel="noopener" aria-label="Rated {RATING} out of 5 from {REVIEWS} Google reviews">{GSMALL}<b>{RATING}</b><span class="st">★★★★★</span><span class="tx">{REVIEWS} reviews</span></a>
<ul class="nav"><li>{a('', 'Home')}</li><li><button type="button" aria-haspopup="true">Roofing{DOWN}</button><div class="drop">{d1}</div></li><li><button type="button" aria-haspopup="true">Roofline{DOWN}</button><div class="drop">{d2}</div></li><li>{a('areas', 'Areas')}</li><li>{a('about', 'About')}</li><li>{a('gallery', 'Gallery')}</li><li>{a('contact', 'Contact')}</li></ul>
<div class="hdr-cta"><a class="hdr-tel" href="tel:{TEL}" aria-label="Call {TEL_H}">{PHONE}<span>{TEL_H}</span></a><a class="btn btn-red btn-sm" href="#quote">Get a free quote</a>
<button class="burger" id="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button></div>
</div></header>
<nav class="mnav" id="mnav" aria-label="Mobile">{a('', 'Home')}{a('roofing')}<div class="sub">{''.join(a(s) for s in NAV1[1:])}</div>{a('fascia-soffits-gutters', 'Roofline & More')}<div class="sub">{d2}</div>{a('areas', 'Areas We Cover')}{a('about', 'About Us')}{a('gallery', 'Gallery')}{a('contact', 'Contact')}<a class="btn btn-red" href="tel:{TEL}">{PHONE}Call {TEL_H}</a></nav>
'''

STAR = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L10 14.9l-5.2 2.8 1-5.9L1.5 7.7l5.9-.8z"/></svg>'
GLOGO = '<svg class="g" viewBox="0 0 48 48" aria-hidden="true"><path fill="#4285F4" d="M45.1 24.5c0-1.6-.1-3.1-.4-4.5H24v8.5h11.8c-.5 2.8-2.1 5.1-4.4 6.7v5.5h7.1c4.2-3.8 6.6-9.5 6.6-16.2z"/><path fill="#34A853" d="M24 46c5.9 0 10.9-2 14.5-5.3l-7.1-5.5c-2 1.3-4.5 2.1-7.4 2.1-5.7 0-10.6-3.9-12.3-9.1H4.4v5.7C8 41.1 15.4 46 24 46z"/><path fill="#FBBC05" d="M11.7 28.2c-.4-1.3-.7-2.7-.7-4.2s.3-2.9.7-4.2v-5.7H4.4A22 22 0 0 0 2 24c0 3.6.9 6.9 2.4 9.9l7.3-5.7z"/><path fill="#EA4335" d="M24 10.7c3.2 0 6.1 1.1 8.4 3.3l6.3-6.3C34.9 4.1 29.9 2 24 2 15.4 2 8 6.9 4.4 14.1l7.3 5.7c1.7-5.2 6.6-9.1 12.3-9.1z"/></svg>'
GBADGE = f'<a class="grev" href="{GREVIEWS}" target="_blank" rel="noopener" aria-label="Rated 4.8 out of 5 on Google - read our reviews">{GLOGO}<span class="gtxt"><b>4.8</b><span class="stars">{STAR*5}</span></span><span class="gsub">Google reviews</span></a>'
OPTS = ['Roof repair / leak', 'Emergency / storm repair', 'New roof / re-roof', 'Fascia, soffits & gutters', 'Gutter repair', 'Velux windows', 'Chimney repair', 'Attic insulation', 'Valley repair', 'Not sure – need advice']
def qcard(page, id_='quote', tag='h2'):
    o = ''.join(f'<option>{e(x)}</option>' for x in OPTS)
    return f'''<div class="qcard qshort rv z" id="{id_}">{GBADGE}<{tag}>Get your free quote</{tag}><p>Tell us about the job and we’ll get straight back to you.</p>
<form class="form qf" data-quote novalidate>
<input type="hidden" name="page" value="{e(page)}"><input class="hp" type="text" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="row row-tel"><div><label for="{id_}-n">Name</label><input id="{id_}-n" name="name" autocomplete="name" placeholder="Your name" maxlength="80" required></div>
<div><label for="{id_}-p">Phone</label><div class="tel"><span class="cc" aria-hidden="true">+353</span><input id="{id_}-p" name="phone" type="tel" inputmode="numeric" autocomplete="tel-national" maxlength="16" placeholder="85 123 4567" aria-label="Phone number, after +353" required></div></div></div>
<div><label for="{id_}-e">Email <small>(optional)</small></label><input id="{id_}-e" name="email" type="email" inputmode="email" autocomplete="email" maxlength="120" placeholder="you@example.com"></div>
<div class="row"><div><label for="{id_}-a">Town / area</label><input id="{id_}-a" name="area" autocomplete="address-level2" maxlength="60" placeholder="e.g. Naas"></div>
<div><label for="{id_}-s">What do you need?</label><select id="{id_}-s" name="service"><option value="">Choose…</option>{o}</select></div></div>
<div><label for="{id_}-m">Details <small>(optional)</small></label><textarea id="{id_}-m" name="message" rows="2" maxlength="1500" placeholder="e.g. leak above the back bedroom"></textarea></div>
<p class="err" role="alert"></p>
<button class="btn btn-red btn-block" type="submit"><span>Send my free quote request</span>{ARR0}</button>
<button type="button" class="wa-alt" data-alt>{WAI}<span>or send it on WhatsApp instead</span></button>
</form>
<p class="form-note">{SHIELD} Fully insured · Available 24/7 · or call <a href="tel:{TEL}">{TEL_H}</a></p></div>'''

def checks(items):
    return '<ul class="checks ">' + ''.join(f'<li>{CHECK}<span>{e(x)}</span></li>' for x in items) + '</ul>'
GSMALL = '<svg class="g" viewBox="0 0 48 48" aria-hidden="true"><path fill="#4285F4" d="M45.1 24.5c0-1.6-.1-3.1-.4-4.5H24v8.5h11.8c-.5 2.8-2.1 5.1-4.4 6.7v5.5h7.1c4.2-3.8 6.6-9.5 6.6-16.2z"/><path fill="#34A853" d="M24 46c5.9 0 10.9-2 14.5-5.3l-7.1-5.5c-2 1.3-4.5 2.1-7.4 2.1-5.7 0-10.6-3.9-12.3-9.1H4.4v5.7C8 41.1 15.4 46 24 46z"/><path fill="#FBBC05" d="M11.7 28.2c-.4-1.3-.7-2.7-.7-4.2s.3-2.9.7-4.2v-5.7H4.4A22 22 0 0 0 2 24c0 3.6.9 6.9 2.4 9.9l7.3-5.7z"/><path fill="#EA4335" d="M24 10.7c3.2 0 6.1 1.1 8.4 3.3l6.3-6.3C34.9 4.1 29.9 2 24 2 15.4 2 8 6.9 4.4 14.1l7.3 5.7c1.7-5.2 6.6-9.1 12.3-9.1z"/></svg>'
def marq(items=None):
    """Trust bar shown under every hero (replaces the old scrolling marquee)."""
    cells = [f'<a href="{GREVIEWS}" target="_blank" rel="noopener">{GSMALL}<b>{RATING} ★</b><span>{REVIEWS} Google reviews</span></a>',
             f'<div>{SHIELD}<b>Fully insured</b><span>&amp; registered</span></div>',
             f'<div>{DOC}<b>{GUARANTEE}</b><span>on our work</span></div>',
             f'<div>{PIN}<b>20+ years’ experience</b><span>Based in Naas, Kildare</span></div>',
             f'<div>{CLOCK}<b>24/7 call-outs</b><span>Free quotes</span></div>']
    return '<div class="trustbar"><div class="wrap">' + ''.join(cells) + '</div></div>\n'
def chips():
    return '<ul class="hchips">' + ''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in ['20+ years’ experience', 'Based in Naas', 'Fully insured', GUARANTEE.capitalize(), 'Free quotes', '24/7 emergency call-outs']) + '</ul>'
def reviews_sec(R, cls='light'):
    if TESTIMONIALS:
        inner = '<div class="grid g3">' + ''.join(f'<figure class="card rv review" style="--d:{i}"><div class="stars">★★★★★</div><blockquote>“{e(q)}”</blockquote><figcaption>{e(n)}, {e(t)}</figcaption></figure>' for i, (q, n, t) in enumerate(TESTIMONIALS)) + '</div>'
    else:
        inner = ''
    return f'''<section class="sec {cls}" id="reviews"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">Reviews</p><h2 class="h2">Rated {RATING} out of 5 <em>on Google</em></h2></div>
<a class="gpanel rv" href="{GREVIEWS}" target="_blank" rel="noopener">{GSMALL}<span class="gnum">{RATING}</span><span><span class="gstars">★★★★★</span><span class="gsub">from {REVIEWS} Google reviews</span></span><span class="btn btn-dark btn-sm">Read our reviews {ARR0}</span></a>{inner}</div></section>
'''
def call_btns(second=None):
    second = second or f'<a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">{WAI}WhatsApp for a free quote</a>'
    return f'<a class="btn btn-red" href="tel:{TEL}">{PHONE}Call {TEL_H}</a>{second}'
def faq_sec(title, faq, cls='paper'):
    items = ''.join(f'<details class="rv"{" open" if i == 0 else ""}><summary>{e(q)}</summary><div class="faq-a"><p>{e(a)}</p></div></details>' for i, (q, a) in enumerate(faq))
    return f'<section class="sec {cls}" id="faq"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">Common questions</p><h2 class="h2">{title}</h2></div><div class="faq">{items}</div></div></section>\n'
def band(R, h, p, eyebrow='Talk to our team'):
    return f'''<section class="sec cta" style="padding-block:clamp(48px,6vw,80px)"><div class="cta-bg" style="background-image:url({R}assets/img/t/jrg-roofing-work-06.webp)"></div><div class="wrap band">
<div class="sec-head rv"><p class="eyebrow">{eyebrow}</p><h2 class="h2">{h}</h2>{f'<p>{p}</p>' if p else ''}</div><div class="hero-btns rv">{call_btns(f'<a class="btn btn-ghost" href="mailto:{MAIL}">{MAILI}{MAIL}</a>')}</div></div></section>
'''
def contact_list(landlines=False):
    ll = f'''<a href="tel:+35345574013"><b>{PHONE}</b><span><small>Kildare office</small>+353 45 574 013</span></a>
<a href="tel:+35315394377"><b>{PHONE}</b><span><small>Dublin office</small>+353 1 539 4377</span></a>''' if landlines else ''
    return f'''<div class="contact-list rv">
<a href="tel:{TEL}"><b>{PHONE}</b><span><small>Call or WhatsApp – 24/7</small>085 222 2047</span></a>
{ll}
<a href="mailto:{MAIL}"><b>{MAILI}</b><span><small>Email</small>{MAIL}</span></a>
<div><b>{PIN}</b><span><small>JRG Roofing</small>Naas, Kildare, Ireland</span></div>
<div><b>{CLOCK}</b><span><small>Opening hours</small>Available 24/7</span></div></div>'''
def contact_sec(R, page):
    return f'''<section class="sec cta" id="contact"><div class="cta-bg" style="background-image:url({R}assets/img/t/jrg-roofing-work-03.webp)"></div><div class="wrap split">
<div><div class="sec-head rv"><p class="eyebrow">Get in touch</p><h2 class="h2">Looking for <em>straight-talking roofers?</em></h2><p>Call JRG Roofing today for honest advice and solid workmanship. Our 24/7 team is ready to help across {AREAS}.</p></div>{contact_list()}</div>
{qcard(page, 'quote2', 'h3')}</div></section>
'''
def footer(R):
    li = lambda s, l=None: f'<li><a href="{R}{s}/">{e(l or LABEL[s])}</a></li>'
    return f'''</main><footer class="ftr"><div class="wrap"><div class="f-grid">
<div><a class="logo" href="{R or './'}"><img src="{R}assets/img/logo-light.webp" width="710" height="375" alt="JRG Roofing" loading="lazy"></a>
<p>JRG Roofing – honest work, done right. Fixing, fitting and maintaining roofs across {AREAS}.</p>
<p>Fully insured · Available 24/7</p></div>
<div><h4>Roofing</h4><ul>{''.join(li(s) for s in NAV1)}</ul></div>
<div><h4>Roofline &amp; More</h4><ul>{''.join(li(s) for s in NAV2)}</ul></div>
<div><h4>Company</h4><ul><li><a href="{R or './'}">Home</a></li>{li('about', 'About Us')}{li('gallery', 'Gallery')}{li('areas', 'Areas We Cover')}{li('contact', 'Contact')}{li('privacy-policy', 'Privacy Policy')}{li('accessibility-statement', 'Accessibility Statement')}</ul></div>
<div><h4>Contact</h4><ul class="f-contact"><li>{PHONE}<a href="tel:{TEL}">085 222 2047 (call or WhatsApp)</a></li><li>{PHONE}<a href="tel:+35345574013">045 574 013 (Kildare office)</a></li><li>{PHONE}<a href="tel:+35315394377">01 539 4377 (Dublin office)</a></li><li>{MAILI}<a href="mailto:{MAIL}">{MAIL}</a></li><li>{PIN}<span>Naas, Kildare, Ireland</span></li><li>{CLOCK}<span>Available 24/7</span></li></ul>
<p class="f-btns"><a class="btn btn-red btn-sm" href="#quote">Get a free quote</a><a class="btn btn-wa btn-sm" href="{WA}" target="_blank" rel="noopener">{WAI}WhatsApp us</a></p></div>
</div><div class="f-areas"><h4>Roofers near you</h4><p>{' · '.join(f'<a href="{R}roofers-{a}/">{e(AREA[a]["name"])}</a>' for a in AREA_ORDER)}</p></div><div class="f-bot"><span>© <span id="yr">2026</span> JRG Roofing · <a href="{R}privacy-policy/">Privacy Policy</a> · <a href="{R}accessibility-statement/">Accessibility Statement</a></span>
<a class="credit" href="https://almlabmarketing.com" target="_blank" rel="noopener">Website by <img src="{R}assets/img/almlab-credit.png" alt="AlmLab" loading="lazy"></a></div></div></footer>
<a class="wa-fab" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp JRG Roofing on {TEL_H}">{WAI}<span>WhatsApp us<small>{TEL_H}</small></span></a>
<div class="mbar"><a class="btn btn-red" href="tel:{TEL}">{PHONE}Call now</a><a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">{WAI}WhatsApp</a></div>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="x" aria-label="Close">{ic('<path d="M18 6 6 18M6 6l12 12"/>')}</button><button class="p" aria-label="Previous">{ic('<path d="m15 18-6-6 6-6"/>')}</button><img alt=""><button class="n" aria-label="Next">{ic('<path d="m9 18 6-6-6-6"/>')}</button><div class="cnt"></div></div>
<script src="{R}assets/site.js?v={V}" defer></script>
</body></html>
'''
def img(R, name, alt, thumb=False, sizes='(max-width:980px) 92vw, 580px', lazy=True):
    w, h = size(name); tw, _ = size(name, True)
    if thumb:
        w, h = size(name, True)
        return f'<img src="{R}assets/img/t/{name}.webp" width="{w}" height="{h}" alt="{e(alt)}"{" loading=\"lazy\"" if lazy else ""} decoding="async">'
    return f'<img src="{R}assets/img/{name}.webp" srcset="{R}assets/img/t/{name}.webp {tw}w, {R}assets/img/{name}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{" loading=\"lazy\"" if lazy else ""} decoding="async">'
def gal(R, names, extra='', start=1):
    return f'<div class="gal {extra}" data-lb>' + ''.join(
        f'<a href="{R}assets/img/{n}.webp">{img(R, n, GALLERY_ALT.get(n, f"Roofing work by JRG Roofing – photo {i}"), thumb=True)}</a>' for i, n in enumerate(names, start)) + '</div>'
def sub_hero(R, bg, crumb, eyebrow, h1, lead, page, extra='', tag=None, lead2='', cls=''):
    return f'''<main id="main">
<section class="hero hero-sub{cls}"><div class="hero-bg" style="background-image:url({R}assets/img/{bg}.webp)"></div><div class="wrap hero-grid"><div>
<nav class="crumbs rv" aria-label="Breadcrumb"><a href="{R}">Home</a><span>›</span><span>{e(crumb)}</span></nav>
<p class="eyebrow rv">{eyebrow}</p><h1 class="split-w">{h1}</h1><p class="lead rv" style="--d:2">{e(lead)}</p>{f'<p class="lead lead-2 rv" style="--d:2">{e(lead2)}</p>' if lead2 else ''}{extra}
<div class="hero-btns rv" style="--d:4">{call_btns()}</div></div>
{tag or HERO_TAG}{qcard(page)}</div></section>
'''
def fix_links(s):
    s = re.sub(r'(?<=["( ,])(?:\.\./)+assets/', '/assets/', s)
    s = re.sub(r'(?<=["( ,])assets/', '/assets/', s)
    s = re.sub(r'href="(?:\.\./|\./)"', 'href="/"', s)
    s = re.sub(r'href="(?:\.\./)?([a-z0-9-]+)/(#[^"]*)?"', r'href="/\1\2"', s)
    return s
def write(path, s):
    p = os.path.join(HERE, path, 'index.html')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(fix_links(s))
TRUST = ['Available 24/7', 'Fully insured', 'Free quotes', 'Dublin', 'Kildare', 'Laois', 'Wicklow']

# ---------------------------------------------------------------- home
def home():
    R = ''
    preload = '<link rel="preload" as="image" href="assets/img/jrg-roofing-work-03.webp">\n'
    s = head(R, 'Roofers Naas & Kildare | JRG Roofing | Dublin, Laois & Wicklow', 'Roofers based in Naas, serving Kildare, Dublin, Laois & Wicklow. JRG Roofing offers roof repairs, Velux window repairs & gutter repair. Available 24/7 contact us today.', '', [faq_ld(HOME_FAQ)], preload) + header(R, '')
    cards = ''.join(
        f'<a class="svc rv" style="--d:{i % 3}" href="{sl}/">{img(R, sl, lab + " by JRG Roofing", thumb=True)}<span class="n">{i + 1:02d}</span><h3>{e(lab)}</h3><p>{e(blurb)}</p><span class="more">Explore {e(lab.lower().replace("velux", "Velux"))} {ARR0}</span></a>'
        for i, (sl, lab, blurb) in enumerate(SERVICES[1:]))
    why = [(CLOCK, 'Available 24/7', 'The Irish weather doesn’t wait, so neither do we. We’re available 24 hours a day for emergencies and all the jobs in between.'),
           (SHIELD, 'Over 20 years’ experience', 'Fully insured, with a 10-year guarantee on our work and over 20 years in the trade.'),
           (DOC, 'Accurate, fair quotes', 'We take a proper look first so the quote we give is accurate and fair.'),
           (HOME, 'Safe and tidy', 'We show up when we say we will, do the work properly, and leave your home safe and tidy.')]
    steps = [('Call or message us', 'Tell us about the leak, the damage or the job you’re planning. We’re available 24/7.'),
             ('We check the roof', 'We take a proper look first, so you get honest advice on what actually needs doing.'),
             ('You get a fair quote', 'An accurate, fair quote – with the timeline explained before any work begins.'),
             ('We do the work properly', 'Solid workmanship with reliable materials, and your home left safe and tidy.')]
    areas = [('kildare', 'Kildare', 'Our home county – we’re based in Naas.'), ('dublin', 'Dublin', 'Roof repairs, new roofs and 24/7 call-outs.'), ('laois', 'Laois', 'Repairs, re-roofs and chimneys across Laois.'), ('wicklow', 'Wicklow', 'Storm repairs, gutters and new roofs.')]
    s += f'''<main id="main">
<section class="hero"><div class="hero-bg" style="background-image:url(assets/img/jrg-roofing-work-03.webp)"></div><div class="wrap hero-grid"><div>
<p class="rv"><span class="pill"><i class="pulse"></i>Available 24/7 · {EXPERIENCE} · {GUARANTEE}</span></p>
<p class="eyebrow rv" style="--d:1">Roofers based in Naas · also covering Dublin, Laois &amp; Wicklow</p>
<h1 class="split-w">Roofers in <em>Naas &amp; Kildare</em></h1>
<p class="lead rv" style="--d:2">Honest work, done right. JRG Roofing is a Naas roofing contractor fixing, fitting and maintaining roofs across Kildare, Dublin, Laois and Wicklow – roof repairs, flat roofs, chimneys, gutters and new roofs. Free quotes, available 24/7.</p>
<div class="rv" style="--d:3">{chips()}</div>
<div class="hero-btns rv" style="--d:4"><a class="btn btn-red" href="tel:{TEL}">{PHONE}Call the team – {TEL_H}</a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">{WAI}WhatsApp for a free quote</a></div></div>
{HERO_TAG}{qcard('Home')}</div></section>
{marq([l for _, l, _ in SERVICES[1:]])}
<section class="sec light" id="about"><div class="wrap split">
<div class="fig-col frame rv l"><div class="fig tall">{img(R, 'jrg-roofing-work-51', GALLERY_ALT['jrg-roofing-work-51'], sizes='(max-width:980px) 92vw, 560px')}<div class="fig-badge"><b>{SHIELD}</b><span>Fully insured &amp; guaranteed<small>Naas, Kildare · available 24/7</small></span></div></div></div>
<div><div class="sec-head rv"><p class="eyebrow">Your local roofing contractor</p><h2 class="h2">Straight-talking roofers, <em>solid workmanship</em></h2><p>At JRG Roofing, we’ve spent over 20 years fixing, fitting and maintaining roofs across Dublin, Kildare, Wicklow and Laois. Our team knows the Irish weather doesn’t wait, so neither do we. We’re available 24 hours a day for emergencies and all the jobs in between.</p><p>People call us because we keep things simple. We show up when we say we will, do the work properly, and leave your home safe and tidy. From roof leaks and storm damage to new builds and attic insulation, every job gets the same care and attention.</p></div>
<div class="note rv"><p>We’ve seen every kind of roof there is, and we treat each one as if it’s our own. Good work lasts, and that’s what we’re known for.</p></div>
<p class="brands-h rv">Quality products we fit</p><ul class="chips brands rv">{''.join(f'<li>{b}</li>' for b in BRANDS)}</ul>
<div class="cta-row rv"><a class="btn btn-dark" href="#quote">Get a free quote {ARR}</a><a class="btn btn-line" href="gallery/">See our work</a></div></div>
</div></section>
<section class="sec paper" id="services"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">Our roofing services</p><h2 class="h2">Roofing services across <em>Kildare, Dublin, Laois &amp; Wicklow</em></h2><p>From roof leaks and storm damage to new builds and attic insulation, every job gets the same care and attention. Explore our services below.</p></div><div class="grid g3">{cards}</div></div></section>
<section class="sec light" id="roofing"><div class="wrap split">
<div><div class="sec-head rv"><p class="eyebrow">Roofing</p><h2 class="h2">Your roof protects <em>everything underneath it</em></h2><p>When it’s solid, you barely think about it. When it’s not, you notice fast.</p><p>We build, maintain, and repair all kinds of home roofs across Dublin, Kildare, Laois and Wicklow. The aim is always the same: to keep your house dry, safe, and looking right. We use reliable materials that can stand up to the Irish weather. Tiles, slates, and lead, all installed properly, with the details done right.</p></div>
<div class="cta-row rv"><a class="btn btn-dark" href="roofing/">Roofing {ARR}</a><a class="btn btn-line" href="tel:{TEL}">Call {TEL_H}</a></div></div>
<div class="fig-col frame rv r"><div class="fig">{img(R, 'roofing', PAGES['roofing']['alt'])}</div></div>
</div></section>
<section class="sec paper"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">Why people call us</p><h2 class="h2">We keep things simple. <em>Good work lasts.</em></h2><p>We show up when we say we will, do the work properly, and leave your home safe and tidy.</p></div><div class="grid g4">{''.join(f'<div class="card rv" style="--d:{i}"><span class="ico">{icn}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>' for i, (icn, h, p) in enumerate(why))}</div></div></section>
{band(R, 'Got a leak or storm damage?', f'Get in touch now — our 24/7 team is ready to help across Dublin, Kildare, Laois and Wicklow.', 'Emergency call-outs')}<section class="sec dark" id="process"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">How it works</p><h2 class="h2">From your first call to <em>a roof done right</em></h2><p>We keep things simple, so you know what to expect at each stage.</p></div><div class="steps">{''.join(f'<div class="step rv" style="--d:{i}"><span class="num">{i + 1:02d}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>' for i, (h, p) in enumerate(steps))}</div></div></section>
<section class="sec dark" id="projects" style="padding-top:0"><div class="wrap"><div class="sec-head rv"><p class="eyebrow">Our work</p><h2 class="h2">See our roofing work <em>for yourself</em></h2><p>Real photos from JRG Roofing jobs – re-roofs, slate roofs, chimneys, flat roofs, Velux windows and repairs.</p></div>
{gal(R, HOME_PREV, 'prev rv')}
<div class="cta-row rv" style="justify-content:center"><a class="btn btn-ghost" href="gallery/">Browse the full gallery {ARR}</a></div></div></section>
<section class="sec light" id="areas"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">Areas we cover</p><h2 class="h2">Roofers based in Naas, covering <em>Kildare, Dublin, Laois &amp; Wicklow</em></h2><p>Available in Kildare, Dublin, Laois, Wicklow and the surrounding areas. Not sure if we cover you? Call us and we’ll confirm.</p></div><div class="grid g4">{''.join(f'<a class="area rv" style="--d:{i}" href="roofers-{sl}/"><h3>{PIN}{a}</h3><p>{e(p)}</p></a>' for i, (sl, a, p) in enumerate(areas))}</div><ul class="chips links rv" style="justify-content:center;margin-top:26px">{''.join(f'<li><a href="roofers-{a}/">{e(AREA[a]["name"])}</a></li>' for a in AREA_ORDER[4:])}</ul><div class="cta-row rv" style="justify-content:center;margin-top:22px"><a class="btn btn-line" href="areas/">All areas we cover {ARR}</a></div></div></section>
{reviews_sec(R, 'paper')}{faq_sec('JRG Roofing <em>FAQ</em>', HOME_FAQ, 'light')}{contact_sec(R, 'Home')}''' + footer(R)
    write('', s)

# ---------------------------------------------------------------- service pages
def service(slug):
    R, p = '../', PAGES[slug]
    plain = LABEL[slug]
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE}, {"@type": "ListItem", "position": 2, "name": plain, "item": SITE + slug + '/'}]}
    s = head(R, p['title'], p['desc'], slug + '/', [faq_ld(p['faq']), crumbs]) + header(R, slug)
    s += sub_hero(R, slug, plain, f'JRG Roofing · {AREAS}', p['h1'], p['lead'], plain,
                  f'<div class="rv" style="--d:3">{chips()}</div>')
    s += marq(TRUST)
    s += f'''<section class="sec light"><div class="wrap split">
<div><div class="sec-head rv" style="margin-bottom:0"><p class="eyebrow">{e(plain)}</p><h2 class="h2">{p['h2']}</h2>{''.join(f'<p>{e(x)}</p>' for x in p['intro'])}</div>
<div class="note rv"><p>{e(p['mid'])} <a href="tel:{TEL}">{TEL_H}</a> · <a href="mailto:{MAIL}">{MAIL}</a></p></div></div>
<div class="fig-col frame rv r"><div class="fig">{img(R, slug, p['alt'])}</div></div>
</div></section>
'''
    lst = ''
    if p['items']:
        lst = f'<div class="card wide rv"><ul class="tick cols">{"".join(f"<li>{CHECK}<span>{e(x)}</span></li>" for x in p["items"])}</ul></div>'
    note = f'<div class="note rv"><p>{e(p["list_note"])}</p></div>' if p.get('list_note') else ''
    s += f'''<section class="sec paper"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">What we do</p><h2 class="h2">{p['list_h']}</h2>{f"<p>{e(p['list_p'])}</p>" if p['list_p'] else ''}</div>{lst}{note}</div></section>
<section class="sec light"><div class="wrap"><div class="grid g2">{''.join(f'<div class="card rv" style="--d:{i}"><span class="ico">{(SPARK, SHIELD)[i]}</span><h3>{e(h)}</h3>{"".join(f"<p>{e(x)}</p>" for x in ps)}</div>' for i, (h, ps) in enumerate(p['blocks']))}</div></div></section>
'''
    s += svc_gal(R, slug)
    s += band(R, e(p['end_h']), e(p['end_p']))
    s += faq_sec(e(p['faq_h']).replace(' FAQ', ' <em>FAQ</em>'), p['faq'])
    others = [x for x in SERVICES if x[0] != slug]
    s += f'<section class="sec light" style="padding-block:clamp(40px,5vw,64px)"><div class="wrap"><div class="sec-head c rv" style="margin-bottom:22px"><p class="eyebrow">More from JRG Roofing</p></div><ul class="chips links rv">{"".join(f"<li><a href={chr(34)}{R}{sl}/{chr(34)}>{e(l)}</a></li>" for sl, l, _ in others)}</ul></div></section>\n'
    s += contact_sec(R, plain) + footer(R)
    write(slug, s)

# ---------------------------------------------------------------- gallery / contact / accessibility
def gallery():
    R = '../'
    s = head(R, 'Gallery | JRG Roofing | Kildare', 'Photos of roofing work by JRG Roofing across Dublin, Kildare, Laois and Wicklow – re-roofs, roof repairs, ridge and valley work, Velux windows and more.', 'gallery/') + header(R, 'gallery')
    s += sub_hero(R, 'jrg-roofing-work-06', 'Gallery', 'Our work', 'Roofing <em>Gallery</em>', f'Photos from roofing jobs our team has carried out across {AREAS}.', 'Gallery',
                  f'<p class="rv" style="--d:3;color:#aeb7c8">{len(GALLERY)} photos of our work</p>')
    s += marq(TRUST)
    s += f'<section class="sec dark"><div class="wrap">{gal(R, GALLERY)}</div></section>\n'
    s += band(R, 'Got a leak or storm damage?', 'Get in touch now — our 24/7 team is ready to help across Dublin, Kildare, Laois and Wicklow.')
    s += contact_sec(R, 'Gallery') + footer(R)
    write('gallery', s)

def contact():
    R = '../'
    s = head(R, 'Contact Us | JRG Roofing | Kildare', 'Contact JRG Roofing Dublin, Kildare, Laois and Wicklow for expert roof repairs, guttering, and insulation services. Call or message our roofing team today.', 'contact/') + header(R, 'contact')
    s += sub_hero(R, 'jrg-roofing-work-03', 'Contact', 'Contact JRG Roofing', 'Contact <em>JRG Roofing</em>', f'Call or message our roofing team today for expert roof repairs, guttering and insulation services across {AREAS}. Available 24/7.', 'Contact')
    s += marq(TRUST)
    s += f'''<section class="sec paper"><div class="wrap split top">
<div><div class="sec-head rv"><p class="eyebrow">JRG Roofing</p><h2 class="h2">Contact <em>details</em></h2><p>Based in Naas, Kildare and available in Kildare, Dublin, Laois, Wicklow and the surrounding areas.</p></div>{contact_list(True)}</div>
<div class="fig-col frame rv r"><div class="fig">{img(R, 'jrg-roofing-work-06', 'JRG Roofing team working from scaffolding on a house roof')}</div></div>
</div></section>
''' + faq_sec('JRG Roofing <em>FAQ</em>', HOME_FAQ, 'light') + footer(R)
    write('contact', s)

def accessibility():
    R = '../'
    s = head(R, 'Accessibility Statement | JRG Roofing | Kildare', 'Ensuring digital accessibility for all users. Read our accessibility statement to learn about our efforts to provide an inclusive online experience.', 'accessibility-statement/') + header(R, 'accessibility-statement')
    s += f'''<main id="main">
<section class="hero hero-sub" style="padding-bottom:56px"><div class="hero-bg" style="background-image:url({R}assets/img/t/jrg-roofing-work-06.webp)"></div><div class="wrap"><nav class="crumbs rv" aria-label="Breadcrumb"><a href="{R}">Home</a><span>›</span><span>Accessibility Statement</span></nav><h1 class="split-w">Accessibility <em>Statement</em></h1></div></section>
<section class="sec light"><div class="wrap"><div class="prose">
<p><strong>Accessibility Statement for www.jrgroofing.ie</strong></p>
<p>At JRG Roofing, we are committed to providing a website that is accessible to all users, regardless of ability. Our website has been developed with accessibility in mind, following best practices in design, structure, and functionality to support inclusive user experiences across all devices and assistive technologies.</p>
<h2>Our Commitment to Accessibility</h2>
<p>We are committed to providing equal access in line with the European Accessibility Act (Directive 2019/882). We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.1, Level AA, the recognised standard for digital accessibility.</p>
<h2>Third-Party Tools and Integrations</h2>
<p>This website may include content, services, or functionality provided by third-party platforms. While we aim for full accessibility across our digital services, we rely on these external providers to maintain accessibility within their own platforms.</p>
<h2>Feedback and Contact</h2>
<p>Accessibility is an ongoing priority, and we are continuously reviewing and enhancing our website to ensure it remains accessible, user-friendly, and inclusive. If you experience any accessibility barriers or have suggestions for improvement, we welcome your feedback and will take appropriate action as soon as possible.</p>
<h2>Accessibility Contact</h2>
<p>Email: <a href="mailto:{MAIL}">{MAIL}</a><br>Phone: <a href="tel:{TEL}">+353 85 222 2047</a></p>
</div></div></section>
''' + contact_sec(R, 'Accessibility Statement') + footer(R)
    write('accessibility-statement', s)

# ---------------------------------------------------------------- area pages (SEO + Google Ads landing pages)
WHY4 = [(CLOCK, 'Available 24/7', 'Leaks and storm damage don’t wait, so neither do we. Call any time, day or night.'),
        (SHIELD, 'Over 20 years’ experience', 'Fully insured, with a 10-year guarantee on our work and over 20 years in the trade.'),
        (DOC, 'Accurate, fair quotes', 'We take a proper look first, so the price we give is accurate and fair. No hidden costs.'),
        (HOME, 'Safe and tidy', 'We show up when we say we will, do the work properly and leave your home safe and tidy.')]
def why_sec(R, where):
    return f'<section class="sec paper"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">Why choose JRG Roofing</p><h2 class="h2">Local roofers {e(where)} <em>can depend on</em></h2></div><div class="grid g4">{"".join(f"<div class={chr(34)}card rv{chr(34)} style={chr(34)}--d:{i}{chr(34)}><span class={chr(34)}ico{chr(34)}>{icn}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>" for i, (icn, h, p) in enumerate(WHY4))}</div></div></section>\n'
def area_chips(R, slugs, title='Other areas we cover'):
    return f'<section class="sec light" style="padding-block:clamp(40px,5vw,64px)"><div class="wrap"><div class="sec-head c rv" style="margin-bottom:22px"><p class="eyebrow">{title}</p></div><ul class="chips links rv" style="justify-content:center">{"".join(f"<li><a href={chr(34)}{R}roofers-{a}/{chr(34)}>Roofers {e(AREA[a][chr(110)+chr(97)+chr(109)+chr(101)])}</a></li>" for a in slugs)}</ul></div></section>\n'
def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}
def svc_ld(name, where, url):
    return {"@context": "https://schema.org", "@type": "Service", "serviceType": name, "name": f"{name} {where}", "url": SITE + url,
            "provider": {"@type": "RoofingContractor", "name": "JRG Roofing", "telephone": "+353 85 222 2047", "url": SITE},
            "areaServed": {"@type": "Place", "name": where}}

def area_page(slug, idx):
    R, a = '../', AREA[slug]
    n, url = a['name'], f'roofers-{slug}'
    faq = [(f'Do you cover {n}?', f'Yes. JRG Roofing covers {a["places"]}. Call {TEL_H} and we’ll confirm we can get to you.'),
           (f'How quickly can you get to {n} in an emergency?', 'Usually within a few hours, depending on where you are and the time of day. We’re available 24/7 for leaks and storm damage.'),
           (f'Do you give free quotes in {n}?', 'Yes. We take a proper look at the roof first so the quote we give is accurate and fair – with no hidden costs.'),
           ('Are you insured?', 'Yes, all our work is fully insured and guaranteed.'),
           ('Do you repair flat roofs as well as pitched roofs?', 'Yes. We handle slate, tile and flat roofs, including flat roofs on extensions, garages and dormers.')]
    title = f'Roofers {n} | Roof Repairs {n} | JRG Roofing'
    desc = f'Local roofers in {n}. JRG Roofing for roof repairs, emergency leaks, gutters, fascia & soffits, chimneys and new roofs in {a["places"]}. Free quotes, 24/7. Call {TEL_H}.'
    pool = [x for x in GALLERY if min(size(x)) >= 1000]
    g = lambda k: pool[(idx * 3 + k) % len(pool)]
    s = head(R, title, desc, url + '/', [faq_ld(faq), crumbs_ld([('Home', ''), ('Areas', 'areas'), (f'Roofers {n}', url)]), svc_ld('Roofing', n, url)]) + header(R, 'areas')
    dr = a.get('drive')
    rest = f'Honest advice and solid workmanship for roof repairs, emergency leaks, flat roofs, gutters, chimneys and new roofs in {n}.'
    first = ('JRG Roofing is based right here in Naas – local roofers, free quotes, 24/7.' if slug == 'naas'
             else f'We’re based in Naas, {dr} from {n} – free quotes, 24/7.' if dr else f'Local roofers covering all of {n} – free quotes, 24/7.')
    s += sub_hero(R, g(0), f'Roofers {n}', f'Roofing contractor · {a["region"]}', f'Roofers in <em>{e(n)}</em>', first, f'Roofers {n}',
                  f'<div class="rv" style="--d:3">{chips()}</div>',
                  tag=f'<p class="m-tag">Roofers based in Naas, serving {e(n)}</p>', lead2=rest, cls=' hero-town')
    s += marq()
    s += f"""<section class="sec light"><div class="wrap split">
<div><div class="sec-head rv" style="margin-bottom:0"><p class="eyebrow">Roofing in {e(n)}</p><h2 class="h2">Your local roofers in <em>{e(n)}</em></h2>{''.join(f'<p>{e(x)}</p>' for x in a['intro'])}</div>
<div class="note rv"><p>Call <a href="tel:{TEL}">{TEL_H}</a> or WhatsApp us a photo of the problem for a quick, honest answer.</p></div>
<div class="cta-row rv"><a class="btn btn-dark" href="#quote">Get a free quote {ARR}</a><a class="btn btn-line" href="tel:{TEL}">Call {TEL_H}</a></div></div>
<div class="fig-col frame rv r"><div class="fig">{img(R, g(1), GALLERY_ALT[g(1)])}</div></div>
</div></section>
<section class="sec paper"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">Common jobs</p><h2 class="h2">Roofing jobs we do in <em>{e(n)}</em></h2></div><div class="card wide rv"><ul class="tick cols">{''.join(f'<li>{CHECK}<span>{e(x)}</span></li>' for x in a['jobs'])}</ul></div></div></section>
"""
    cards = ''.join(f'<a class="svc rv" style="--d:{i % 3}" href="{R}{sl}/">{img(R, sl, lab + " by JRG Roofing", thumb=True)}<span class="n">{i + 1:02d}</span><h3>{e(lab)}</h3><p>{e(blurb)}</p><span class="more">Learn more {ARR0}</span></a>'
                    for i, (sl, lab, blurb) in enumerate(SERVICES[1:]))
    s += f'<section class="sec light"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">Our services</p><h2 class="h2">Roofing services in <em>{e(n)}</em></h2><p>Every job gets the same care and attention, big or small.</p></div><div class="grid g3">{cards}</div></div></section>\n'
    county = 'kildare' if (slug in KILDARE_TOWNS or slug in ('kildare', 'laois')) else None if slug == 'wicklow' else 'dublin'
    if county:
        cn = LP_COUNTIES[county][0]
        s += f'<section class="sec light" style="padding-top:0"><div class="wrap"><div class="sec-head c rv" style="margin-bottom:18px"><p class="eyebrow">Popular in {e(n)}</p></div><ul class="chips links rv" style="justify-content:center">{"".join(f"<li><a href={chr(34)}{R}{st}-{county}/{chr(34)}>{e(lab)}</a></li>" for st, lab, _, _ in SVC_LP)}</ul></div></section>\n'
    pics = [g(k) for k in range(2, 8)]
    s += f'<section class="sec dark"><div class="wrap"><div class="sec-head rv"><p class="eyebrow">Our work</p><h2 class="h2">Recent roofing work <em>by our team</em></h2><p>Photos from JRG Roofing jobs – re-roofs, ridge work, repairs and roof windows.</p></div>{gal(R, pics, "prev rv")}<div class="cta-row rv" style="justify-content:center"><a class="btn btn-ghost" href="{R}gallery/">Browse the full gallery {ARR}</a></div></div></section>\n'
    s += why_sec(R, n)
    s += reviews_sec(R)
    s += band(R, f'Roof leak or storm damage in {e(n)}?', 'Get in touch now – our 24/7 team is ready to help.', 'Emergency call-outs')
    s += faq_sec(f'Roofers {e(n)} <em>FAQ</em>', faq)
    s += area_chips(R, a['near'] + [x for x in ('dublin', 'kildare') if x != slug and x not in a['near']])
    s += contact_sec(R, f'Roofers {n}') + footer(R)
    write(url, s)

def lp_page(stem, label, base, blurb, county):
    R = '../'
    cn, near = LP_COUNTIES[county]
    url = f'{stem}-{county}'
    bp = PAGES[base]
    items = bp['items'] or AREA[county]['jobs']
    if stem == 'flat-roof-repairs':
        items = ['Flat roof leak repairs', 'Repairs to cracked, blistered or worn coverings', 'Flat roofs on extensions, garages and dormers', 'Flat roof replacement', 'Flashings, upstands and edge trims', 'Roof lights and flat roof windows']
    faq = [(f'Do you do {label.lower()} across {cn}?', f'Yes. We cover all of {AREA[county]["places"]}. Call {TEL_H} and we’ll confirm.'),
           ('Do you give free quotes?', 'Yes. We take a proper look first so the quote is accurate and fair, with no hidden costs.'),
           ('How fast can you come out?', 'Usually within a few hours for emergencies, depending on where you are. We’re available 24/7.'),
           ('Is your work insured and guaranteed?', 'Yes, all our work is fully insured and guaranteed.')]
    title = f'{label} {cn} | Free Quotes, 24/7 | JRG Roofing'
    desc = f'{label} in {cn} by JRG Roofing. {blurb} Fully insured, available 24/7. Call {TEL_H} for a free quote.'
    s = head(R, title, desc, url + '/', [faq_ld(faq), crumbs_ld([('Home', ''), (LABEL[base], base), (f'{label} {cn}', url)]), svc_ld(label, cn, url)]) + header(R, base)
    s += sub_hero(R, base, f'{label} {cn}', f'JRG Roofing · {cn}', f'{e(label)} <em>{e(cn)}</em>',
                  f'{blurb} Local roofers covering all of {cn}. Free quotes and available 24/7.', f'{label} {cn}',
                  f'<div class="rv" style="--d:3">{chips()}</div>',
                  tag=f'<p class="m-tag">{e(label)} · based in Naas, serving {e(cn)}</p>')
    s += marq()
    intro = bp['intro'] if stem != 'flat-roof-repairs' else [
        'Flat roofs on extensions, garages and dormers are one of the most common sources of leaks. Water sits on the surface, coverings crack and blister with age, and joints around flashings and roof lights open up.',
        'We find where the water is getting in, repair it properly and tell you honestly if the roof is due for replacement.']
    s += f"""<section class="sec light"><div class="wrap split">
<div><div class="sec-head rv" style="margin-bottom:0"><p class="eyebrow">{e(label)} in {e(cn)}</p><h2 class="h2">{e(label)} you can rely on in <em>{e(cn)}</em></h2>{''.join(f'<p>{e(x)}</p>' for x in intro)}<p>{e(AREA[county]['intro'][0])}</p></div>
<div class="cta-row rv"><a class="btn btn-dark" href="#quote">Get a free quote {ARR}</a><a class="btn btn-line" href="tel:{TEL}">Call {TEL_H}</a></div></div>
<div class="fig-col frame rv r"><div class="fig">{img(R, base, f'{label} by JRG Roofing in {cn}')}</div></div>
</div></section>
<section class="sec paper"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">What we do</p><h2 class="h2">{e(label)} services in <em>{e(cn)}</em></h2></div><div class="card wide rv"><ul class="tick cols">{''.join(f'<li>{CHECK}<span>{e(x)}</span></li>' for x in items)}</ul></div></div></section>
"""
    s += svc_gal(R, base)
    s += why_sec(R, cn)
    s += reviews_sec(R)
    s += band(R, f'Need {e(label.lower())} in {e(cn)}?', 'Call now – our 24/7 team is ready to help.', 'Talk to our team')
    s += faq_sec(f'{e(label)} {e(cn)} <em>FAQ</em>', faq)
    s += area_chips(R, near, f'{label} near you')
    s += contact_sec(R, f'{label} {cn}') + footer(R)
    write(url, s)

def areas_hub():
    R = '../'
    s = head(R, 'Areas We Cover | Roofers Dublin, Kildare, Wicklow & Laois | JRG Roofing', 'JRG Roofing covers all of Dublin, Kildare, Wicklow and Laois – roof repairs, emergency leaks, gutters, chimneys and new roofs. Find your area.', 'areas/') + header(R, 'areas')
    s += sub_hero(R, 'jrg-roofing-work-03', 'Areas we cover', 'Areas we cover', 'Roofers across <em>Kildare &amp; Dublin</em>', f'Based in Naas, Kildare and available 24/7 across {AREAS}. Find your area below.', 'Areas', tag=HERO_TAG)
    regions = ['south-dublin', 'north-dublin', 'inner-dublin', 'dublin-3', 'dublin-4', 'dublin-6']
    grp = [('Counties', ['kildare', 'dublin', 'laois', 'wicklow']), ('Kildare towns', KILDARE_TOWNS), ('West Dublin', WEST_DUBLIN), ('Dublin regions', regions),
           ('Dublin suburbs', [x for x in AREA_ORDER if x not in ['kildare', 'dublin', 'laois', 'wicklow'] + KILDARE_TOWNS + WEST_DUBLIN + regions])]
    s += '<section class="sec light"><div class="wrap">' + ''.join(f'<div class="sec-head rv" style="margin:{"0" if i == 0 else "40px"} 0 18px"><h2 class="h2" style="font-size:clamp(24px,2.4vw,32px)">{t}</h2></div><div class="grid g4">{"".join(f"<a class={chr(34)}area rv{chr(34)} href={chr(34)}{R}roofers-{a}/{chr(34)}><h3>{PIN}{e(AREA[a][chr(110)+chr(97)+chr(109)+chr(101)])}</h3><p>{e(AREA[a][chr(112)+chr(108)+chr(97)+chr(99)+chr(101)+chr(115)])}</p></a>" for a in sl)}</div>' for i, (t, sl) in enumerate(grp)) + '</div></section>\n'
    s += '<section class="sec paper"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">Popular services</p><h2 class="h2">Roofing services in <em>Dublin &amp; Kildare</em></h2></div>' + ''.join(
        f'<div class="sec-head c rv" style="margin:24px 0 14px"><h3>{cn}</h3></div><ul class="chips links rv" style="justify-content:center">{"".join(f"<li><a href={chr(34)}{R}{st}-{c}/{chr(34)}>{e(lab)} {cn}</a></li>" for st, lab, _, _ in SVC_LP)}</ul>'
        for c, (cn, _) in sorted(LP_COUNTIES.items(), key=lambda x: x[0] != 'kildare')) + '</div></section>\n'
    s += contact_sec(R, 'Areas') + footer(R)
    write('areas', s)

def about():
    R = '../'
    s = head(R, 'About JRG Roofing | Roofers Based in Naas, Kildare', f'JRG Roofing is a roofing contractor based in Naas, Co. Kildare. Over 20 years’ experience, fully insured and registered, {GUARANTEE} and rated {RATING} on Google. Covering Kildare, Dublin, Laois and Wicklow.', 'about/',
             [crumbs_ld([('Home', ''), ('About', 'about')])]) + header(R, 'about')
    s += sub_hero(R, 'jrg-roofing-work-06', 'About', 'About JRG Roofing', 'About <em>JRG Roofing</em>',
                  'Straight-talking roofers based in Naas, Co. Kildare. Honest work, done right – across Kildare, Dublin, Laois and Wicklow.', 'About', f'<div class="rv" style="--d:3">{chips()}</div>')
    s += marq()
    steps = [('Call or message us', 'Ring or WhatsApp 085 222 2047 – any time, day or night. Send a photo if you can.'),
             ('We check the roof', 'We take a proper look first, so you get honest advice on what actually needs doing.'),
             ('You get a fair quote', 'A free, accurate quote with the timeline explained before any work begins.'),
             ('We do the work properly', 'Solid workmanship, reliable materials, your home left safe and tidy – and our 10-year guarantee.')]
    s += f"""<section class="sec light"><div class="wrap split">
<div class="fig-col frame rv l"><div class="fig tall">{img(R, 'jrg-roofing-work-28', GALLERY_ALT['jrg-roofing-work-28'], sizes='(max-width:980px) 92vw, 560px')}<div class="fig-badge"><b>{SHIELD}</b><span>Fully insured &amp; registered<small>Based in Naas, Co. Kildare</small></span></div></div></div>
<div><div class="sec-head rv"><p class="eyebrow">Who we are</p><h2 class="h2">Roofers from Naas, <em>doing it properly</em></h2>
<p>JRG Roofing is run by James and his team from Naas, Co. Kildare, with over 20 years’ experience in the trade. We fix, fit and maintain roofs across Kildare, Dublin, Laois and Wicklow, for homeowners, landlords and businesses.</p>
<p>People call us because we keep things simple. We show up when we say we will, take a proper look before we quote, do the work properly and leave your home safe and tidy. The Irish weather doesn’t wait, so neither do we – we’re available 24/7 for emergencies.</p></div>
<div class="note rv"><p>We’ve seen every kind of roof there is, and we treat each one as if it’s our own. Good work lasts, and that’s what we’re known for.</p></div></div>
</div></section>
<section class="sec paper"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">What we do</p><h2 class="h2">Every kind of roof, <em>big job or small</em></h2></div>
<div class="card wide rv"><ul class="tick cols">{''.join(f'<li>{CHECK}<span>{e(l)}</span></li>' for _, l, _ in SERVICES[1:])}</ul></div></div></section>
<section class="sec dark" id="process"><div class="wrap"><div class="sec-head c rv"><p class="eyebrow">How a job runs</p><h2 class="h2">From your first call to <em>a roof done right</em></h2></div><div class="steps">{''.join(f'<div class="step rv" style="--d:{i}"><span class="num">{i + 1:02d}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>' for i, (h, p) in enumerate(steps))}</div></div></section>
<section class="sec dark" style="padding-top:0"><div class="wrap"><div class="sec-head rv"><p class="eyebrow">The team at work</p><h2 class="h2">Our roofers <em>on the job</em></h2></div>{VIDEO(R)}{gal(R, pics(23, 51, 29, 27, 34, 49, 35, 50, 24, 17, 3, 6), 'prev rv')}</div></section>
"""
    s += why_sec(R, 'Kildare and Dublin') + reviews_sec(R) + contact_sec(R, 'About') + footer(R)
    write('about', s)

def privacy():
    R = '../'
    s = head(R, 'Privacy Policy | JRG Roofing', 'How JRG Roofing collects, uses and protects the personal information you share with us through this website.', 'privacy-policy/') + header(R, 'privacy-policy')
    s += f"""<main id="main">
<section class="hero hero-sub" style="padding-bottom:56px"><div class="hero-bg" style="background-image:url({R}assets/img/t/jrg-roofing-work-06.webp)"></div><div class="wrap"><nav class="crumbs rv" aria-label="Breadcrumb"><a href="{R}">Home</a><span>›</span><span>Privacy Policy</span></nav><h1 class="split-w">Privacy <em>Policy</em></h1></div></section>
<section class="sec light"><div class="wrap"><div class="prose">
<p>This policy explains how JRG Roofing (“we”, “us”), Naas, Co. Kildare, Ireland, handles personal information collected through www.jrgroofing.ie. We are the data controller for this information. Contact: <a href="mailto:{MAIL}">{MAIL}</a> · <a href="tel:{TEL}">+353 85 222 2047</a>.</p>
<h2>What we collect</h2>
<p>When you request a quote, we collect the details you enter: your name, phone number, email address (optional), town or area, the service you need and any details you add. If you contact us by phone, WhatsApp or email, we receive the information you choose to share.</p>
<h2>Why we use it</h2>
<p>We use your details only to respond to your enquiry, arrange a visit, give you a quote and carry out any work you ask us to do. Our legal basis is taking steps at your request before entering into a contract, and our legitimate interest in replying to enquiries. We do not sell your information or use it for unrelated marketing.</p>
<h2>Who processes it</h2>
<p>Quote requests sent through the website form are delivered to our inbox by Web3Forms, a form-delivery service. If you choose to send your request by WhatsApp, it is handled by WhatsApp (Meta). This website is hosted by Vercel, and web fonts are loaded from Google Fonts, which means your browser connects to Google’s servers. These providers may process data outside the EEA under appropriate safeguards.</p>
<h2>Cookies</h2>
<p>This website does not use advertising or analytics cookies. If that changes, we will update this policy and ask for your consent where required.</p>
<h2>How long we keep it</h2>
<p>We keep enquiry details for as long as needed to deal with your request and any resulting work, and for as long as required for our accounts and legal obligations.</p>
<h2>Your rights</h2>
<p>You can ask us for a copy of your information, ask us to correct or delete it, or object to how we use it, by emailing <a href="mailto:{MAIL}">{MAIL}</a>. You also have the right to complain to the Data Protection Commission (www.dataprotection.ie).</p>
</div></div></section>
""" + contact_sec(R, 'Privacy Policy') + footer(R)
    write('privacy-policy', s)

def notfound():
    R = '/'
    s = head(R, 'Page not found | JRG Roofing', 'The page you are looking for could not be found.', '404') + header(R, '')
    s = s.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex">')
    s += f"""<main id="main"><section class="hero hero-sub" style="padding-bottom:64px"><div class="hero-bg" style="background-image:url({R}assets/img/t/jrg-roofing-work-06.webp)"></div><div class="wrap">
<p class="eyebrow">Error 404</p><h1>Sorry, that page <em>isn’t here</em></h1><p class="lead">The page may have moved. Try one of these, or call us on <a href="tel:{TEL}" style="color:#fff">{TEL_H}</a>.</p>
<div class="hero-btns"><a class="btn btn-red" href="/">Go to the home page</a><a class="btn btn-ghost" href="/roof-repairs">Roof repairs</a><a class="btn btn-ghost" href="/contact">Contact us</a></div></div></section>
""" + footer(R)
    open(os.path.join(HERE, '404.html'), 'w', encoding='utf-8').write(fix_links(s))

if __name__ == '__main__':
    home()
    for slug in PAGES: service(slug)
    gallery(); contact(); accessibility(); privacy(); about(); areas_hub(); notfound()
    for i, a in enumerate(AREA_ORDER): area_page(a, i)
    for c in LP_COUNTIES:
        for st, lab, base, blurb in SVC_LP: lp_page(st, lab, base, blurb, c)
    urls = ([''] + list(PAGES) + ['roofers-' + a for a in AREA_ORDER] + [f'{st}-{c}' for c in LP_COUNTIES for st, *_ in SVC_LP]
            + ['areas', 'about', 'gallery', 'contact', 'privacy-policy', 'accessibility-statement'])
    open(os.path.join(HERE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
    open(os.path.join(HERE, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
    print('built', len(urls), 'pages')
