import re,sys
p='index.html'; s=open(p,encoding='utf-8').read()
orig=s
# 1) nav link
old='<a href="#commissioning" style="color:#a12b2b;font-weight:800">COMMISSIONING</a>'
assert s.count(old)==1
s=s.replace(old,'<a href="#owner-dec7" style="color:#a12b2b;font-weight:800">OWNER ITEMS</a>\n          '+old)
# 2) hero eyebrow + day summary
i=s.index('<section class="hero-content">'); j=s.index('<h1>Murch Solar Project Control Dashboard</h1>')
hero='''<section class="hero-content">
        <p class="eyebrow"><strong style="color:#0c6b48">PIS ACCEPTED</strong> (Owner certificate Dec 3) | Update <strong>Mon Dec 7</strong> &middot; Owner call 1:00 PM ET | <strong>8 GreenSol staff on site daily</strong>, 8 AM&ndash;4 PM</p>
        <details class="hero-day"><summary>Dec 7 &middot; PIS accepted; Owner open items for today&rsquo;s call</summary><ul>
          <li><strong>PIS ACCEPTED:</strong> Owner Acceptance of PIS Certificate dated Dec 3, signed copy received Dec 7.</li>
          <li><strong>ANEMOMETER (Owner&rsquo;s #1):</strong> PJM closes the substation Dec 8 without it. Provisional unit sourced (due ~Dec 3, confirm installed); contract units 3 weeks, EOSOL scope.</li>
          <li><strong>INVERTER PLATFORMS:</strong> Owner wants the steel platforms; earth pads seen as provisional and not compacted. Design package owed for approval.</li>
          <li><strong>SWPPP:</strong> weekly consultant inspections, last Dec 1. Owner wants it closed; NOT needs stabilization, realistic in spring.</li>
          <li><strong>OPEN:</strong> capacity &amp; availability test procedure, tracker commissioning (GameChange app), fibre conduit to 48th St, permanent power (Consumers Energy), wire-management rings, PV as-builts.</li>
        </ul></details>
        '''
s=s[:i]+hero+s[j:]
# 3) new section after #status
anchor='      <section class="section" id="commissioning">'
assert s.count(anchor)==1
R=lambda item,pill,cls,ans,nxt,det: f'''            <tr><td><strong>{item}</strong></td><td><span class="{cls}">{pill}</span></td><td>{ans}<details class="assess"><summary>Detail</summary>{det}</details></td><td>{nxt}</td></tr>
'''
rows=''.join([
R('Site presence','Clarify','pill-watch','8 GreenSol staff on site daily, 8 AM&ndash;4 PM. Report of an empty site is incorrect.','Offer daily sign-in sheet to Owner site manager; written staffing plan if requested.',
  'Current work: LV reel collection and surplus cable removal; 20 two-string harnesses Area D; wire-management rings; spare-parts inventory; broken-module palletizing; general cleanup; street sweeping; BMP repairs. Equipment kept: 2 generators, 2 buggies, telehandler, sweeper, office, client trailer, safety trailer.'),
R('SWPPP / civil','Open','pill-watch','Weekly consultant inspections, filed on SharePoint (09 Environment &rsaquo; 02.0_SWPPP inspections). Last Dec 1.','Joint walk SWCA + consultant + Topland; fix Area B gully; NOT in spring.',
  'Dec 1 findings: sediment track-out on 50th Ave access points; silt fence down in Areas A and C (stabilized, can be removed); minor gully erosion Area B reaching the access road; substation driveway needs stabilization; Area F silt fence well maintained. Inspections Oct 1, 6, 13, 22, 29; Nov 5, 12, 19, 24; Dec 1. Owner (Dec 2) wants SWPPP closed; Notice of Termination requires stabilization first.'),
R('GameChange direct-pay request','Hold','pill-bad','No position on the call; commercial (Germ&aacute;n / Sergio) leads.','Any direct pay = 3-party agreement, credit to EPC price, lien release.',
  'GameChange also gates tracker commissioning: node-controller scan needs their app enabled; fibre converters for MCU 13 (EW) are their supply. Substantial completion: Owner to talk to GameChange Dec 4.'),
R('Inverter platforms','Open','pill-bad','Owner wants steel platforms; earth pads viewed as provisional, not compacted. Keeping them needs an approved design.','Engineering proposals this week; commit a date for the design package + compaction tests.',
  'Bonilla Dec 1: no design received from engineering, drawing a sketch. Adolfo Dec 1: proposals expected this week to price. Backfill cost owed (Axel).'),
R('Wire management','Open','pill-watch','Rings behind modules; purchase still pending.','Supplier quote + lead time (Axel); quantity + rate (Audelio).',
  'Requested Dec 1; no answer yet.'),
R('Internet / permanent power','Open','pill-watch','Frontier waiting on confirmation; conduit substation building &rarr; 48th St crossing proposed as a change order. Permanent LV power in progress with Consumers Energy.','GreenSol go / no-go on the conduit.',
  'Bonilla Dec 3.'),
R('COD: 100% output','Open','pill-watch','All inverters energized Nov 24; last two brought into communication with Sungrow Dec 1.','Tracker commissioning (GameChange); 20 Area D harnesses.',
  'INV-15 was last (heaters in 3 of 4 DC cabinets for moisture).'),
R('COD: as-builts','Open','pill-watch','Substation as-built package sent for review Dec 3.','Date for PV as-builts not yet committed.',
  'Box link shared by Daniel Morilla Dec 3.'),
R('Capacity &amp; availability tests','Open','pill-watch','Procedure being written from the contract (Bonilla, with Adolfo).','Commit delivery date; availability now, capacity when irradiance meets the minimum.',
  'No record yet that it was sent to the Owner.'),
R('Anemometer','Critical','pill-bad','Provisional unit sourced; PJM closes the substation Dec 8 without it.','Confirm installed today.',
  'Contract units: 3-week lead time, EOSOL scope under the SCADA contract.'),
])
sec=f'''      <section class="section" id="owner-dec7" aria-label="Owner open items Dec 7">
        <div class="section-heading compact">
          <p class="eyebrow">Owner open items | Call with the Owner, Mon Dec 7, 1:00 PM ET</p>
          <h2>Owner questions &mdash; GreenSol position</h2>
        </div>
        <div class="table-wrap">
          <table class="sub-table">
            <colgroup><col style="width:17%"><col style="width:10%"><col style="width:43%"><col style="width:30%"></colgroup>
            <thead><tr><th>Item</th><th>Status</th><th>Position</th><th>Next step</th></tr></thead>
            <tbody>
{rows}            </tbody>
          </table>
        </div>
        <p class="brief-note">Internal only. Sources: Germ&aacute;n / Bonilla / Adolfo emails Nov 24&ndash;Dec 3, consultant SWPPP report Dec 1, Owner PIS certificate Dec 3.</p>
      </section>
'''
s=s.replace(anchor,sec+anchor)
open(p,'w',encoding='utf-8').write(s)
print(len(orig),len(s))
