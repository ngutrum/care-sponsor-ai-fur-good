from pathlib import Path
for p in [Path('browser/index.html'),Path('care-sponsor/web/index.html')]:
 is_browser=str(p).startswith('browser')
 s=p.read_text()
 s=s.replace('<option value="B">Sponsor B</option>','<option value="B">Sponsor B</option><option value="staff">Staff (demo)</option>')
 s=s.replace('See the pet you help thrive.','A little care. A closer connection.')
 s=s.replace('Share a monthly care contribution, catch their daily moments and help another animal feel at home.','Support a rescue pet monthly. Watch short, staff-approved moments and see its care routine.')
 s=s.replace('<div id="progress-summary" class="subtle"></div>', '<div id="progress-summary" class="subtle"></div><div id="care-records" class="row"></div>')
 s=s.replace('Staff decides feeding and play for every pet. No food or service is purchased by a click.','All pets receive appropriate food and care, sponsored or not. Extra treats and play are recorded only when suitable; no care is withheld.')
 s=s.replace('Uncertain candidates are held.','Uncertain candidates are held. AI does not identify an animal perfectly. No sponsor replay until staff confirms identity and privacy.')
 s=s.replace('<details><summary>Staff controls</summary><p class="notice">Mark adoption, stop renewal and revoke access. The freed tag is reassigned to a new fictional pet.</p><div class="row" id="adopt-buttons"></div></details>', '<div id="review-panel"></div><details id="staff-operations"><summary>Staff controls</summary><p class="notice">Mark adoption, stop renewal and revoke access. The freed tag is reassigned to a new fictional pet.</p><div class="row" id="adopt-buttons"></div></details>')
 s=s.replace('Visual nearest-neighbor matching, continuity checks and motion scoring select the replay.', 'Species-aware conservative matching, continuity checks and motion scoring propose a replay for staff review.')
 s=s.replace('visual nearest-neighbor matching, continuity checks, AprilTag comparison and motion scoring.', 'species-aware conservative matching, continuity checks, AprilTag comparison and motion scoring.')
 s=s.replace("let a=state.actor;$('actor').value=a;$('monthly').textContent='Your monthly total · RM '+fmt(state.total);", "let a=state.actor,staff=a==='staff';$('actor').value=a;$('monthly').textContent=staff?'Staff workspace · simulated':'Your monthly total · RM '+fmt(state.total);$('staff-operations').hidden=!staff;$('setprice').disabled=!staff;")
 if is_browser:
  s=s.replace('let v=CareSandbox.replay(h);body.append(v,','let v=CareSandbox.authorizedReplay(state.room_result.run,id,\'sponsor\');body.append(v,')
  s=s.replace('let v=CareSandbox.replay(h);$(\'evidence\')','let v=CareSandbox.authorizedReplay(result.run,id,\'diagnostic\');$(\'evidence\')')
 else:
  pass
 s=s.replace("if(p.status==='waiting'){if(state.subs[a].includes(id))", "if(p.status==='waiting'){if(staff){body.append(el('p','fine','Manage care and review below.'))}else if(state.subs[a].includes(id))")
 s=s.replace("You support '+p.name+'. Your digital updates are unlocked.", "You support '+p.name+'. Staff-approved moments appear here.")
 s=s.replace('AI-selected motion highlight · ','Staff-approved AI motion highlight · ')
 s=s.replace('No verified candidate clip yet. Run the AI lab or wait for a clear moment.','No approved moment yet. A clip may be held when identity or privacy is uncertain.')
 s=s.replace("$('adopt-buttons').append(btn(", "if(staff)$('adopt-buttons').append(btn(")
 s=s.replace("Help more pets enjoy daily treats and play. Staff participation is not inferred from payment.", "Help provide consistent rescue care. Support does not determine access to basic care.")
 s=s.replace("$('clock-label').textContent=state.clock+' · Care window';", """$('clock-label').textContent=state.clock+' · Care window';
 $('care-records').replaceChildren();
 for(let [id,p] of active){let c=el('div','subtle');c.append(el('b','',p.name),el('div','fine',({'recorded':'Extra care recorded (simulated)','not_applicable':'Not suitable today (simulated)'})[state.care_log[state.clock+':'+id]]||'No extra-care record yet'));if(staff){c.append(btn('Record treat / play',()=>action('care',{pet:id,value:'recorded'}),'small'),btn('Not suitable',()=>action('care',{pet:id,value:'not_applicable'}),'outline small'))}$('care-records').append(c)}
 """)
 s=s.replace("if(!polling)$('status').textContent='Completed '+result.frames+' sampled frames. '+(result.source==='room'?'Subscribe to view a candidate replay.':'Results stay in the diagnostic lab, separate from sponsorship profiles.')", "if(!polling)$('status').textContent='Completed '+result.frames+' sampled frames. '+(result.source==='room'?'Staff review required; no automatic replay release.':'Results stay in the diagnostic lab, separate from sponsorship profiles.')")
 # staff panel renders only current candidate with ID+privacy attestations.
 q="""$('review-panel').replaceChildren();
 if(staff){
 let host=$('review-panel'),room=state.room_result;host.append(el('h3','','Review queue'));
 for(let [id,p] of Object.entries(state.pets)){if(p.status!=='waiting')continue;
 let c=el('div','subtle'),h=room?.highlights?.[id];c.append(el('b','',p.name));
 if(!h||room.versions[id]!==p.version){c.append(el('p','fine','HOLD · no reliable candidate for this pet'));host.append(c);continue}
 let status=state.reviews[room.run+':'+id]||'pending';c.append(el('p','fine','Candidate · '+status.toUpperCase()+' · '+fmt(h.start)+'–'+fmt(h.end)+' s'));
 REPLAY
 let l1=el('label','row'),l2=el('label','row'),i1=el('input'),i2=el('input');i1.type=i2.type='checkbox';l1.append(i1,document.createTextNode('Identity checked'));l2.append(i2,document.createTextNode('No other pet or person visible'));
 let approve=btn('Approve replay',()=>action('review',{run:room.run,pet:id,decision:'approved',identity_confirmed:i1.checked,privacy_confirmed:i2.checked}),'small');approve.disabled=true;
 i1.onchange=i2.onchange=()=>approve.disabled=!(i1.checked&&i2.checked);
 c.append(l1,l2,approve,btn('Hold / revoke',()=>action('review',{run:room.run,pet:id,decision:'held'}),'outline small'));host.append(c);
 }
 }
 """
 q=q.replace('REPLAY',"c.append(CareSandbox.authorizedReplay(room.run,id,'staff'));" if is_browser else "let v=el('video','video');v.src='/api/reviewclip/'+room.run+'/'+id;v.controls=true;v.muted=true;v.playsInline=true;c.append(v);")
 s=s.replace("$('ledger').replaceChildren();",q+"$('ledger').replaceChildren();",1)
 # User can inspect status immediately and show staff-only controls. Inputs accessible.
 s=s.replace('<label>Example price per share (RM/month)</label>','<label for="price">Example price per share (RM/month)</label>')
 s=s.replace('<label>Multi-pet discount (%)</label>','<label for="discount">Multi-pet discount (%)</label>')
 s=s.replace('Cancel current mock subscriptions before changing base price.','Only Staff mode can change example pricing; cancel active subscriptions first.')
 s=s.replace('sponsorclip','sponsorclip')
 # Mobile layout improvement: avoid large heading and scroll overflow.
 s=s.replace('</style>', '.replay{margin:12px 0}.replay button{margin-top:8px}.review-panel .subtle{margin:8px 0}.subtle label{margin:8px 0}.subtle button{margin-right:6px;margin-top:5px}#care-records .subtle{flex:1;min-width:180px}#review-panel h3{margin-top:15px}#review-panel .subtle{border:1px solid var(--line)}[hidden]{display:none!important}button:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #cb8748;outline-offset:3px}@media(max-width:450px){header .pill{display:none}header section{gap:8px}.hero h1{font-size:32px}.hero p{font-size:14px}.card{padding:14px}.pet{padding:0}.input{min-width:0}.kpis{grid-template-columns:1fr 1fr}}\n</style>')
 p.write_text(s)
