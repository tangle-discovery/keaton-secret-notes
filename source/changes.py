# Every change to the posted page, in order: (what was there, what is there now).
CHANGES = [
# --- the note code
("'use strict';\n/* ---- a line becomes a course.", "'use strict';\n" + CODEC + "\n/* ---- a line becomes a course."),
# --- ink that is not there until he has run it
("let C=null,strokes=[],who='open'", "let unread=false,wet=0,given=0,C=null,strokes=[],who='open'"),
("drawInk(0,penAt);\n    if(lead){", "const pn=unread?wet:penAt;drawInk(0,pn);\n    if(lead){"),
("if(s.e.k==='dot')drawInk(0,penAt,s.e.S);if(s.e.k==='run'&&!s.air)drawInk(0,penAt,s.e.S,",
 "if(s.e.k==='dot')drawInk(0,pn,s.e.S);if(s.e.k==='run'&&!s.air)drawInk(0,pn,s.e.S,"),
("still=gap<.02&&phase==='write'?still+dt:0;steps(o0,rs);",
 "still=gap<.02&&phase==='write'?still+dt:0;steps(o0,rs);if(unread){const k=inkAt(C,rs);if(k!==null)wet=Math.max(wet,rs>=C.L-.001?Infinity:k);}"),
("go=(w,st,o={})=>{who=w;", "go=(w,st,o={})=>{unread=!!o.unread;wet=0;given=0;who=w;"),
("typed!==null&&!base.length||who==='open'?3:7", "typed!==null&&!base.length||who==='open'||who==='note'?3:7"),
# --- the opening writes itself
("go('open',word(slim?'Bus\\nter':'Buster'),{live:true,phase:'show'});rs=C.L*(calm?1:.42);vmax=8;",
 "go('open',word(slim?'watch\\nthis':'watch this'),{live:calm,unread:!calm,phase:'show'});if(calm)rs=C.L;vmax=9;"),
("if(hold>(who==='open'?3:6.5)&&!calm){finT=-1;rs=0;rv=0;hold=0;}",
 "if(hold>(who==='open'?2.5:6.5)&&!calm){if(who==='open')again();else{finT=-1;rs=0;rv=0;hold=0;}}"),
("/* ---- drawing */", """// a note arrives: an empty page, and the writing comes out from under his feet
const again=()=>{shed();unread=true;wet=0;cover=0;live=false;finT=-1;rs=rv=0;hold=0;phase=who==='open'?'show':'run';showBtn=false;stare();ui();};
const deliver=n=>{shed();key.value='';paint(n.colour);colourNext=n.colour+1;go('note',n.words?word(n.words):n.strokes.map(p=>Object.assign(Note.round(p),{line:p.length>1})),{unread:true});vmax=clamp(C.L/8,6.4,34);};
/* ---- drawing */"""),
# --- words and buttons
('<p id="say">Write <button id="type">or type</button> a name.<br>Buster Keaton will run it.</p>',
 '<p id="say">Write <button id="type">or type</button> a note.<br>Buster Keaton delivers it.</p>\n<button id="got" aria-haspopup="dialog">Paste a note</button>'),
('<title>Write a name. Buster Keaton will run it.</title>', '<title>Write a note. Buster Keaton delivers it.</title>'),
('content="Buster Keaton, filmed in 1927, runs along your handwriting and dives off the end."',
 'content="Send someone a note. Buster Keaton, filmed in 1927, writes it out under his feet as he runs."'),
('Film of Buster Keaton runs along handwriting. Draw a name with a finger, pen or mouse, or type one."',
 'Film of Buster Keaton runs across it and handwriting appears under his feet. Draw a note with a finger, pen or mouse, or type one."'),
('<button id="save" class="a" aria-label="Save a picture" aria-haspopup="dialog">Save<span class="more"> a picture</span></button><button id="new" class="b">New name</button></div>',
 '<button id="send" class="a" aria-haspopup="dialog">Send it</button><button id="new" class="b">New note</button><button id="again" class="a">Again</button><button id="back" class="b">Write back</button></div>'),
('<dialog id="keep" ', """<dialog id="out" class="slip" aria-labelledby="outh"><div><h2 id="outh">Your note, in a link</h2><textarea id="code" readonly rows="7" spellcheck="false" aria-label="Your note, in a link"></textarea>
<p id="outp">Your friend opens it, and Keaton starts to run.</p><p class="row"><button id="copy" class="k">Copy</button><button id="save">Keep a picture</button><button id="outx">Close</button></p></div></dialog>
<dialog id="in" class="slip" aria-labelledby="inh"><div><h2 id="inh">Paste a note</h2><textarea id="paste" rows="7" spellcheck="false" autocomplete="off" autocorrect="off" autocapitalize="off" aria-label="Paste a note here" placeholder="https://"></textarea>
<p id="inp" role="status">The whole link you were sent.</p><p class="row"><button id="run" class="k">Run it</button><button id="inx">Close</button></p></div></dialog>
<dialog id="keep" """),
("[data-s=write] #done,[data-s=write] #undo,[data-s=done] #save,[data-s=done] #new{display:block}",
 "[data-s=write] #done,[data-s=write] #undo,[data-s=done] #send,[data-s=done] #new,[data-s=read] #again,[data-s=read] #back{display:block}"),
("#sorry{display:none;", """#got{position:fixed;right:calc(20px + env(safe-area-inset-right));top:calc(8px + env(safe-area-inset-top));font-size:20px;padding:0 8px;text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:1.5px}[data-s=write] #got,[data-s=busy] #got,.told #got{visibility:hidden}
.slip{margin:auto;width:min(520px,calc(100vw - 24px));max-width:none;max-height:calc(100vh - 16px);overflow:auto;border:0;padding:22px 24px 14px;background:#f3e7c9;color:#141210;font-size:18px;line-height:1.3;box-shadow:0 10px 30px rgba(0,0,0,.35)}.slip::backdrop{background:rgba(0,0,0,.25)}
.slip h2{font-size:24px;font-weight:500;margin-bottom:12px}.slip textarea{display:block;width:100%;resize:none;border:0;border-radius:0;outline:0;padding:12px;background:#fffaf0;color:inherit;font:16px/1.4 "Courier New",Courier,monospace;-webkit-user-select:text;user-select:text;margin-bottom:12px}.slip textarea:focus{box-shadow:0 0 0 2px #141210}
.slip .row{display:flex;flex-wrap:wrap;gap:4px 18px;margin-top:10px}.slip button{text-decoration:underline;text-underline-offset:4px}.slip .k{background:#141210;color:#fffaf0;padding:0 24px;min-height:48px;text-decoration:none}.slip button:focus-visible{outline-color:#141210}
#sorry{display:none;"""),
("#foot{right:8px;bottom:", "#got{right:6px;top:4px;font-size:18px}.slip{padding:16px 16px 8px}.slip textarea{padding:10px}.slip .row{gap:4px 10px}.slip .k{padding:0 16px}#foot{right:8px;bottom:"),
("?'open':showBtn?'done':", "?'open':showBtn?(who==='note'?'read':'done'):"),
# room at the top for the paste button
("const K=keys(),b=berth(),l=vw*(phone()?.035:.045),t=Math.max(14,vh*.045)+", "const K=keys(),b=berth(),l=vw*(phone()?.035:.045),t=Math.max(52,vh*.045)+"),
# --- anything drawn or typed on a note joins it, so a note can be added to and passed on
("if(typed===null){if(!v.trim())return;if(who==='own'&&strokes.length)",
 "if(unread&&who==='note'){key.value='';return;}info(false);if(v.length>=100)note(`That's as far as he can run.`);if(typed===null){if(!v.trim())return;if((who==='own'||who==='note')&&strokes.length)"),
("const more=()=>{if(", "const more=()=>{const read=who==='note';unread=false;if(read){cover=Infinity;given=strokes.length;}if("),
("const blank=keep=>{", "const blank=keep=>{unread=false;given=0;"),
("info(false);snd.wake();down={id:", "const shut=!$('#info').hidden;info(false);snd.wake();if(shut||who==='note'&&!showBtn)return;down={id:"),
# --- the two slips
("$('#shut').onclick=()=>keep.close();", """$('#shut').onclick=()=>keep.close();
const out=$('#out'),inn=$('#in'),box=$('#paste'),code=$('#code'),TELL=$('#inp').textContent;
const copy=()=>{code.focus({preventScroll:true});code.setSelectionRange(0,code.value.length);let ok=false;try{ok=document.execCommand('copy');}catch(_){}$('#copy').textContent=ok?'Copied':'Copy';if(!ok)$('#outp').textContent='It is selected. Copy it from there.';};
$('#send').onclick=()=>{if(!C||!C.els.length)return;key.blur();info(false);const t=typed!==null&&!base.length?[...typed.normalize('NFC')].filter(c=>!NO.test(c)||/\\d/.test(c)).join('').trim().replace(/ +/g,' '):'';const n=t&&[...t].every(c=>c===' '||known(c))?Note.words(t,colour):Note.write(C.S,colour);code.value='Buster Keaton has a note for you: https://disco.tangle.tools/posts/6e781d80bc5bbf5c9e11515933eb88b9#'+n.replace(/ /g,'');$('#copy').textContent='Copy';out.showModal();code.style.height='auto';code.style.height=Math.min(code.scrollHeight,innerHeight*.42)+'px';code.scrollTop=0;$('#copy').focus();};
$('#copy').onclick=copy;$('#outx').onclick=()=>out.close();
$('#got').onclick=()=>{snd.wake();info(false);key.blur();box.value='';$('#inp').textContent=TELL;inn.showModal();box.focus();};
const open1=n=>{inn.close();deliver(n);cv.focus({preventScroll:true});};
// a whole note runs the moment it lands. Anything else waits for the button.
box.addEventListener('input',()=>{const n=Note.read(box.value);if(n)open1(n);else $('#inp').textContent=n===false?'Part of this note got lost on the way. Copy the whole link.':box.value.trim()?"That isn't a note, but he'll run it anyway.":TELL;});
$('#run').onclick=()=>{const v=box.value.trim(),n=Note.read(v);if(n)return open1(n);if(n===false||!v)return;const w=word(v.slice(0,100).replace(/\\s+/g,' '));if(!w.length){$('#inp').textContent="He can't run along that.";return;}open1({words:v.slice(0,100).replace(/\\s+/g,' '),colour:colourNext%5});};
$('#inx').onclick=()=>inn.close();for(const d of [out,inn])d.addEventListener('click',e=>{if(e.target===d&&(e.clientX||e.clientY)){const r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close();}});
$('#again').onclick=()=>{snd.wake();again();};$('#back').onclick=()=>{snd.wake();info(false);blank();cv.focus({preventScroll:true});};"""),
("key.blur();info(false);$('#pic').src=picture();", "key.blur();info(false);out.close();$('#pic').src=picture();"),
("if(keep.open||e.isComposing", "if(document.querySelector('dialog[open]')||e.isComposing"),
# --- the notice the Hershey letters ask for, which the first page left out
("<p>Typed letters come from the Hershey fonts, or are traced from the fonts on your device. The piano is made in your browser.</p>",
 "<p>This is a changed copy of an earlier page, Write a name. Buster Keaton will run it.</p><p>Typed letters come from the Hershey Fonts, created by Dr. A. V. Hershey while working at the U. S. National Bureau of Standards, or are traced from the fonts on your device. The piano is made in your browser.</p>"),
("<script>window.META=", """<!-- The Hershey Fonts were originally created by Dr. A. V. Hershey while working at the U. S. National Bureau of Standards.
The format of the Font data in this distribution was originally created by James Hurt, Cognition, Inc., 900 Technology Park Drive, Billerica, MA 01821 (mit-eddie!ci-dandelion!hurt) -->
<script>window.META="""),
# --- a small line that was sent as a line arrives as a line, never as a dot
("if(L<.3||Math.hypot(bb[2]-bb[0],bb[3]-bb[1])<spot)", "if(!(pts.line&&L>.05)&&(L<.3||Math.hypot(bb[2]-bb[0],bb[3]-bb[1])<spot))"),
("strokes=strokes.map(s=>s.map(p=>[p[0]*z,p[1]*z]));", "strokes=strokes.map(s=>Object.assign(s.map(p=>[p[0]*z,p[1]*z]),{line:s.line}));"),
# --- a note takes thinking about: he waits longer before he decides you have finished
(",30,58),REST=4;", ",30,58),REST=9;"),
# --- longer notes, and a word when they are too long
('maxlength="40"', 'maxlength="100"'),
("for(let n=1;n<=Math.min(5,", "for(let n=1;n<=Math.min(7,"),
# --- undo takes back what you added, never what you were sent
("const undo=()=>{if(pen||who!=='own'||!strokes.length)return;if(typed!==null){key.value=[...key.value].slice(0,-1).join('');words();return;}",
 """const settle=()=>{who='note';typed=null;base=[];key.value='';C=build(strokes,3);rs=C.L;rv=0;live=true;cover=penAt=Infinity;phase='show';finT=FACE+.1;hold=0;showBtn=true;ui();};
const undo=()=>{if(pen||who!=='own'||!strokes.length)return;if(typed!==null){key.value=[...key.value].slice(0,-1).join('');words();if(given&&!key.value.trim())settle();return;}
  if(given&&strokes.length<=given)return settle();"""),
("strokes=strokes.slice(0,-1);ink();", "strokes=strokes.slice(0,-1);if(given&&strokes.length===given)return settle();ink();"),
# --- a colon with both its dots
('".":[10,[[5,7,4,8,5,9,6,8,5,7]]],', '".":[10,[[5,7,4,8,5,9,6,8,5,7]]],":":[10,[[5,-3,4,-2,5,-1,6,-2,5,-3],[5,7,4,8,5,9,6,8,5,7]]],'),
# --- typed letters keep their shapes at any size: only a full stop or the dot on an i is a dot, never the bar of a t
("return best.L.flatMap((l,i)=>l.s.map(s=>s.map(p=>[(p[0]+(txt.includes('\\n')&&i?w0-l.w:0))*q,(p[1]+i*30*z)*q])));};",
 "return best.L.flatMap((l,i)=>l.s.map(s=>{const o=s.map(p=>[(p[0]+(txt.includes('\\n')&&i?w0-l.w:0))*q,(p[1]+i*30*z)*q]),b=bbox([o]);o.line=Math.hypot(b[2]-b[0],b[3]-b[1])>3.2*z*q;return o;}));};"),
("...w.map(s=>s.map(p=>[p[0]+base.at0[0],p[1]+base.at0[1]]))]", "...w.map(s=>Object.assign(s.map(p=>[p[0]+base.at0[0],p[1]+base.at0[1]]),{line:s.line}))]"),
("const info=v=>{$('#info').hidden=!v;", "const info=v=>{$('#info').hidden=!v;body.classList.toggle('told',v);"),
# --- a link carries a note: it is there when the page starts, or arrives while it runs
("open();focus(); // the button", """const linked=()=>{let h='';try{h=decodeURIComponent(location.hash.slice(1));}catch(_){}const n=Note.read(h);if(n)open1(n);else if(n===false)note('Part of this note got lost on the way. Ask for the whole link.');return !!n;};
slim=phone();if(!linked())open();addEventListener('hashchange',linked);focus(); // the button"""),
]
