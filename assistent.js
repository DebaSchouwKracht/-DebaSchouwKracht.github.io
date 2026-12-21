(() => {
"use strict";
const phone="31659012504";
const wa="https://wa.me/"+phone+"?text=";
const css=document.createElement("style");
css.textContent=
"#deba-help{position:fixed;right:20px;bottom:84px;z-index:40;font:16px/1.5 system-ui,-apple-system,sans-serif;color:#102b43;max-width:calc(100vw - 28px)}"+
"#deba-help *{box-sizing:border-box}#deba-help [hidden]{display:none!important}#deba-help button,#deba-help input{font:inherit}#deba-help button{cursor:pointer}#deba-help :focus-visible{outline:3px solid #1976aa;outline-offset:3px}"+
"#deba-help .dh-launch{margin-left:auto;display:flex;align-items:center;gap:8px;min-height:48px;border:1px solid #102b43;border-radius:28px;padding:10px 18px;background:#102b43;color:white;font-weight:750;box-shadow:0 4px 18px #102b4330}"+
"#deba-help .dh-dot{display:inline-grid;place-items:center;width:25px;height:25px;border-radius:50%;background:#e5ad54;color:#102b43;font-weight:800}"+
"#deba-help .dh-greeting{width:330px;max-width:100%;margin-bottom:10px;background:white;border:1px solid #cbd9e1;border-radius:14px;box-shadow:0 8px 26px #102b4326;padding:16px}"+
"#deba-help .dh-greeting p{margin:8px 0 12px;font-size:16px}#deba-help .dh-greeting strong{font-size:17px}"+
"#deba-help .dh-top{display:flex;justify-content:space-between;align-items:center;gap:10px}#deba-help .dh-close{border:0;background:transparent;color:inherit;width:44px;height:44px;font-size:27px;line-height:1;border-radius:8px;flex-shrink:0}"+
"#deba-help .dh-panel{width:365px;max-width:100%;background:white;border:1px solid #cbd9e1;border-radius:15px;box-shadow:0 8px 30px #102b4333;overflow:hidden;margin-bottom:10px;display:flex;flex-direction:column;max-height:min(610px,calc(100dvh - 170px))}"+
"#deba-help .dh-header{background:#102b43;color:white;padding:13px 15px;display:flex;align-items:center;justify-content:space-between;gap:8px}#deba-help .dh-header strong{display:block;font-size:17px}#deba-help .dh-header small{display:block;color:#e3edf2;font-size:13px}"+
"#deba-help .dh-scroll{padding:14px;overflow:auto;overscroll-behavior:contain;min-height:0}"+
"#deba-help .dh-message{background:#f0f4f6;padding:11px 13px;border-radius:10px;margin-bottom:10px;white-space:pre-line;overflow-wrap:anywhere}#deba-help .dh-user{background:#102b43;color:white;margin-left:28px}"+
"#deba-help .dh-options{display:grid;gap:8px;margin:12px 0}#deba-help .dh-option,#deba-help .dh-action{display:block;text-align:left;width:100%;border:1px solid #b5c5ce;background:white;color:#102b43;border-radius:8px;padding:10px 12px;min-height:46px;font-weight:650;text-decoration:none}"+
"#deba-help .dh-primary{background:#146b43;color:white;border:1px solid #146b43;border-radius:8px;display:block;width:100%;min-height:46px;text-align:center;padding:11px 14px;font-weight:750;text-decoration:none}"+
"#deba-help .dh-actions{display:grid;gap:8px;margin-top:8px}#deba-help .dh-form{border-top:1px solid #d5e0e6;padding:10px;display:flex;gap:7px;flex-shrink:0}#deba-help .dh-form input{flex:1;min-width:0;border:1px solid #9aabb7;border-radius:8px;padding:10px;font-size:16px}#deba-help .dh-form button{border:0;background:#e5ad54;color:#102b43;font-weight:750;border-radius:8px;padding:10px}"+
"#deba-help .dh-note{font-size:12px;color:#425667;margin:0;padding:0 12px 9px}"+
"@media(max-width:800px){#deba-help{right:14px;bottom:calc(78px + env(safe-area-inset-bottom));max-width:calc(100vw - 28px)}#deba-help .dh-panel{max-height:min(570px,calc(100dvh - 190px - env(safe-area-inset-bottom)))}#deba-help .dh-launch{min-height:46px}}"+
"@media(max-height:500px){#deba-help .dh-greeting{display:none!important}#deba-help .dh-panel{max-height:calc(100dvh - 120px)}}";
document.head.append(css);
const root=document.createElement("aside");root.id="deba-help";root.setAttribute("aria-label","Digitale hulp van Deba Schouwkracht");
root.innerHTML='<div class="dh-greeting" id="dh-greeting" hidden><div class="dh-top"><strong>Welkom bij Deba Schouwkracht!</strong><button class="dh-close" id="dh-dismiss" type="button" aria-label="Welkomstbericht sluiten">×</button></div><p>Goedendag! Kan ik u helpen met een veegbeurt of de gratis woningcheck?</p><button class="dh-primary" id="dh-start" type="button">Ja, help mij verder</button></div><section class="dh-panel" id="dh-panel" aria-label="Gesprek met de digitale assistent" hidden><div class="dh-header"><div><strong>Deba Assistent</strong><small>Automatische digitale hulp · geen medewerker</small></div><button class="dh-close" id="dh-close" type="button" aria-label="Gesprek sluiten">×</button></div><div class="dh-scroll" id="dh-scroll"><div id="dh-log" role="log" aria-live="polite" aria-label="Gesprek"></div><div class="dh-options" id="dh-options" aria-label="Kies een vraag"></div></div><form class="dh-form" id="dh-form"><input id="dh-input" aria-label="Uw vraag" placeholder="Stel uw vraag..." maxlength="350" autocomplete="off" required><button type="submit">Stuur</button></form><p class="dh-note">De assistent gebruikt vaste antwoorden. Uw tekst blijft in deze pagina, totdat u zelf WhatsApp opent. Deel geen gevoelige gegevens.</p></section><button class="dh-launch" id="dh-launch" type="button" aria-controls="dh-panel" aria-expanded="false"><span class="dh-dot" aria-hidden="true">?</span> Hulp nodig?</button>';
document.body.append(root);
const $=id=>document.getElementById("dh-"+id);
const mobileLayout=window.matchMedia("(max-width:800px)");
const contactBar=document.querySelector(".rust-contactbar");
const mobileCss=document.createElement("style");
mobileCss.textContent="@media(max-width:800px){.rust-contactbar.dh-integrated{grid-template-columns:repeat(3,minmax(0,1fr));gap:7px}.rust-contactbar.dh-integrated>a{font-size:clamp(13px,3.8vw,16px);min-width:0;padding:8px 4px}.rust-contactbar.dh-integrated>a[href^='https://wa.me/']{background:#146b43;border-color:#146b43;color:white}.rust-contactbar.dh-integrated .dh-launch{min-height:50px;border:1px solid #102b43;background:#102b43;color:white;border-radius:8px;font:750 clamp(13px,3.8vw,16px)/1.2 system-ui,sans-serif;padding:8px 4px;cursor:pointer;min-width:0}.rust-contactbar.dh-integrated .dh-launch .dh-dot{display:none}#deba-help{bottom:calc(68px + env(safe-area-inset-bottom))}#deba-help .dh-greeting{display:none!important}#deba-help .dh-panel{max-height:min(570px,calc(100dvh - 155px - env(safe-area-inset-bottom)))}}";
document.head.append(mobileCss);
function placeLauncher(){
 const launch=$("launch");if(!contactBar)return;
 if(mobileLayout.matches){
  contactBar.classList.add("dh-integrated");contactBar.append(launch);
  launch.lastChild.textContent=" Hulp";
  launch.setAttribute("aria-label","Hulp nodig? Open digitale assistent");
 }else{
  contactBar.classList.remove("dh-integrated");root.append(launch);
  launch.lastChild.textContent=" Hulp nodig?";
 }
}
placeLauncher();
if(mobileLayout.addEventListener)mobileLayout.addEventListener("change",placeLauncher);else if(mobileLayout.addListener)mobileLayout.addListener(placeLauncher);

let started=false,interacted=false,timer;
const questions=[["price","Wat kost schoorsteenvegen?"],["appointment","Ik wil een afspraak maken"],["house","Bekijk mijn woning in 3D"],["method","Hoe gaat schoorsteenvegen?"],["certificate","Krijg ik een veegbewijs?"],["other","Andere diensten"],["review","Ik wil een beoordeling schrijven"]];
function remember(){try{sessionStorage.setItem("debaGreetingSeen","1");}catch(e){}}
function seen(){try{return sessionStorage.getItem("debaGreetingSeen")==="1";}catch(e){return false;}}
function dismiss(){interacted=true;clearTimeout(timer);$("greeting").hidden=true;remember();}
function message(text,user=false){const div=document.createElement("div");div.className="dh-message"+(user?" dh-user":"");div.textContent=text;$("log").append(div);return div;}
function actions(items){const div=document.createElement("div");div.className="dh-actions";items.forEach(a=>{const link=document.createElement("a");link.className=a.primary?"dh-primary":"dh-action";link.textContent=a.label;link.href=a.url;if(a.url.startsWith("https://wa.me/")||a.url.startsWith("https://g.page/")){link.target="_blank";link.rel="noopener noreferrer";}if(a.url==="#wc"||a.url==="#diensten")link.addEventListener("click",()=>close(false));div.append(link);});$("log").append(div);}
function scroll(){const sc=$("scroll");sc.scrollTop=Math.max(0,$("log").offsetHeight-sc.clientHeight);}
function whatsapp(text){return {label:"Stuur een WhatsApp",url:wa+encodeURIComponent(text),primary:true};}
const call={label:"Bel 06 59 01 25 04",url:"tel:+31659012504"};
const home=document.getElementById("wc")!==null;
function answer(key,q){
 if(q)message(q,true);
 let txt="",links=[];
 switch(key){
 case "price":txt="Voor één standaard rookkanaal: €75 als uw adres op een bestaande route past, of €110 als we speciaal voor u rijden. Beide tarieven zijn inclusief voorrijkosten en veegbewijs. U krijgt de totaalprijs vooraf.";links=[whatsapp("Goedendag Deba Schouwkracht, ik wil graag een schoorsteenveegbeurt aanvragen. Mijn postcode is: "),call];break;
 case "appointment":txt="Natuurlijk! Stuur ons uw postcode, huisnummer en gewenste dienst. Een medewerker bespreekt vervolgens een geschikt moment met u. Dit is nog geen bevestigde afspraak.";links=[whatsapp("Goedendag Deba Schouwkracht, ik wil graag een afspraak maken.\nPostcode en huisnummer: \nGewenste dienst: "),call];break;
 case "house":txt="Met de gratis woningchecker kunt u uw dak, bouwjaar en indien beschikbaar een 3D-model van uw gebouw bekijken. Dit is geen veiligheidsinspectie.";links=[{label:"Open gratis woningchecker",url:home?"#wc":"/#wc",primary:true}];break;
 case "method":txt="Wij reinigen het rookkanaal en bespreken eventuele bijzonderheden. Waar mogelijk gebeurt dit van binnenuit, met speciale apparatuur. Indien nodig bekijken wij of werkzaamheden via het dak mogelijk zijn.";links=[{label:"Meer over schoorsteenvegen",url:"/schoorsteenvegen.html"},whatsapp("Goedendag, ik heb een vraag over de werkwijze bij schoorsteenvegen.")];break;
 case "certificate":txt="Ja, na de uitgevoerde veegbeurt ontvangt u een veegbewijs. Verzekeraars vragen vaak om een bewijs van een jaarlijkse veegbeurt. Het veegbewijs is bij de prijs inbegrepen. Het is geen bouwkundige goedkeuring of garantie dat een rookkanaal volledig veilig is.";links=[whatsapp("Goedendag, ik wil graag een veegbeurt inclusief veegbewijs aanvragen.")];break;
 case "other":txt="Wij helpen ook met camera-inspectie, pelletkachelonderhoud, dakgoten reinigen (vanaf € 3,25 per meter), zonnepanelen reinigen (vanaf € 6,50 per paneel) en andere onderhoudsdiensten.";links=[{label:"Bekijk alle diensten",url:home?"#diensten":"/#diensten"},whatsapp("Goedendag Deba Schouwkracht, ik wil graag informatie over: ")];break;
 case "review":txt="Heeft u gebruikgemaakt van onze diensten? Deel gerust uw eerlijke ervaring op Google of in ons gastenboek. Zowel positieve als kritische feedback is welkom.";links=[{label:"Schrijf een Google-review",url:"https://g.page/r/CbF59Guz404-ECE/review",primary:true},{label:"Gastenboek",url:"/#gastenboek"}];break;
 case "region":txt="Wij zijn gevestigd in Noord-Brabant en werken door heel Nederland. Stuur uw postcode, dan bespreken we de mogelijkheden.";links=[whatsapp("Goedendag, werken jullie ook op mijn postcode: ")];break;
 case "frequency":txt="Bij regelmatig gebruik is minimaal één keer per jaar vegen een gangbaar advies. Bij intensief gebruik kan vaker onderhoud nodig zijn. Volg ook de instructies van uw fabrikant en verzekeraar.";links=[whatsapp("Goedendag, ik wil graag advies over het onderhoud van mijn rookkanaal.")];break;
 case "emergency":txt="Bij brand, vermoeden van koolmonoxide of acuut gevaar: ga naar buiten, blijf buiten en bel 112. Gebruik de kachel niet bij twijfel over de veiligheid. Deze digitale assistent kan geen noodsituatie beoordelen.";links=[{label:"Bel 112 bij acuut gevaar",url:"tel:112"}];break;
 default:txt="Ik kan deze vraag niet betrouwbaar beantwoorden. Een medewerker van Deba helpt u graag persoonlijk verder via WhatsApp of telefonisch.";links=[whatsapp("Goedendag Deba Schouwkracht, mijn vraag is:\n"+(q||"")),call];
 }
 message(txt);actions(links);scroll();
}
function choose(text){const t=text.toLowerCase();if(/schoorsteenbrand|koolmonoxide|\bco.melder\b|brand in|staat in brand|rookvergiftiging|brandlucht|rook in (huis|kamer)/.test(t))return "emergency";if(/review|beoordeling|gastenboek|recensie/.test(t))return "review";if(/3d|woningcheck|luchtfoto|bouwjaar|gebouwhoogte/.test(t))return "house";if(/dakgoot|dakgoten|zonnepaneel|zonnepanelen|pellet|camera|inspectie|ventilatie/.test(t))return "other";if(/veegbewijs|certificaat|verzekering/.test(t))return "certificate";if(/hoe vaak|jaarlijks|frequentie/.test(t))return "frequency";if(/regio|werkgebied|heel nederland|komen jullie|waar werken/.test(t))return "region";if(/prijs|kost|tarief|hoeveel|euro/.test(t))return "price";if(/afspraak|inplannen|boeken|wanneer|beschikbaar|bellen/.test(t))return "appointment";if(/hoe gaat|hoe werkt|binnenuit|werkwijze|via het dak/.test(t))return "method";return "unknown";}
function open(){dismiss();$("panel").hidden=false;$("launch").setAttribute("aria-expanded","true");if(!started){started=true;message("Goedendag! Welkom bij Deba Schouwkracht. Ik ben de digitale assistent. Waarmee kan ik u helpen?");questions.forEach(([key,label])=>{const b=document.createElement("button");b.type="button";b.className="dh-option";b.textContent=label;b.addEventListener("click",()=>{answer(key,label);});$("options").append(b);});} $("close").focus();}
function close(focus=true){dismiss();$("panel").hidden=true;$("launch").setAttribute("aria-expanded","false");if(focus)$("launch").focus();}
$("launch").addEventListener("click",()=>{$("panel").hidden?open():close();});
$("start").addEventListener("click",open);$("dismiss").addEventListener("click",dismiss);$("close").addEventListener("click",()=>close());
root.addEventListener("keydown",e=>{if(e.key==="Escape"){if(!$("panel").hidden)close();else dismiss();}});
$("form").addEventListener("submit",e=>{e.preventDefault();const q=$("input").value.trim();if(!q)return;$("input").value="";answer(choose(q),q);});
document.getElementById("wc-form")?.addEventListener("focusin",()=>{if($("panel").hidden)dismiss();});
if(!seen()&&!mobileLayout.matches)timer=setTimeout(()=>{if(mobileLayout.matches||interacted||document.hidden||root.contains(document.activeElement)||document.activeElement?.matches("input,textarea,select")||window.scrollY>=350)return;$("greeting").hidden=false;remember();},7000);
})();
