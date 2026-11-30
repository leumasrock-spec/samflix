#!/usr/bin/env python3
"""Gera data/bioresumido.json (seção BioResumido 3D) e data/apoio.json (Material de apoio por temas).
Assuntos do BioResumido extraídos do bundle público https://bioresumido.com/assets/explorar-*.js
(grupos, subgrupos e imagens públicas); sem login. Todos os cards linkam para a home pública."""
import json, pathlib
D = pathlib.Path(__file__).resolve().parent
HOME = "https://bioresumido.com/"
B = "https://bioresumido.com/assets/"
IMG = json.load(open(D/'data/bioresumido_imgs.json'))  # slug -> /assets/...webp (público)
NOME = {
 "sistema-cardiovascular":"Sistema cardiovascular","sistema-nervoso":"Sistema nervoso","sistema-esqueletico":"Sistema esquelético",
 "sistema-muscular":"Sistema muscular","sistema-respiratorio":"Sistema respiratório","sistema-digestorio":"Sistema digestório",
 "sistema-urinario":"Sistema urinário","sistema-reprodutor":"Sistema reprodutor","sistema-endocrino":"Sistema endócrino",
 "sistema-imunologico":"Sistema imunológico","sistema-tegumentar":"Sistema tegumentar",
 "celula-bacteriana":"Célula bacteriana","celula-animal":"Célula animal","celula-vegetal":"Célula vegetal",
 "nucleo":"Núcleo","mitocondria":"Mitocôndria","ribossomo":"Ribossomo","complexo-de-golgi":"Complexo de Golgi",
 "reticulo-endoplasmatico":"Retículo endoplasmático","lisossomo":"Lisossomo",
 "tecido-epitelial":"Tecido epitelial","tecido-conjuntivo":"Tecido conjuntivo","tecido-adiposo":"Tecido adiposo",
 "tecido-cartilaginoso":"Tecido cartilaginoso","tecido-osseo":"Tecido ósseo","sangue":"Sangue","tecido-muscular":"Tecido muscular",
 "tecido-nervoso":"Tecido nervoso","tecidos-vegetais":"Tecidos vegetais",
 "dna":"DNA","rna":"RNA","cromossomo":"Cromossomo","gene":"Gene","mitose":"Mitose","meiose":"Meiose","cariotipo":"Cariótipo","mutacao":"Mutação",
 "zigoto":"Zigoto","morula":"Mórula","blastula":"Blástula","gastrula":"Gástrula","neurula":"Nêurula",
 "folhetos-germinativos":"Folhetos germinativos","organogenese":"Organogênese","anexos-embrionarios":"Anexos embrionários",
 "raiz":"Raiz","caule":"Caule","folha":"Folha","flor":"Flor","fruto":"Fruto","semente":"Semente","fotossintese":"Fotossíntese",
 "poriferos":"Poríferos","cnidarios":"Cnidários","platelmintos":"Platelmintos","nematodeos":"Nematódeos","aneliedeos":"Anelídeos",
 "moluscos":"Moluscos","artropodes":"Artrópodes","cordados":"Cordados","peixes":"Peixes","anfibios":"Anfíbios","repteis":"Répteis",
 "aves":"Aves","mamiferos":"Mamíferos",
 "virus":"Vírus","bacteriofago":"Bacteriófago","bacteria":"Bactéria","archaea":"Archaea","fungo":"Fungo","levedura":"Levedura",
 "protozoario":"Protozoário","alga-unicelular":"Alga unicelular",
}
SIS = ["sistema-cardiovascular","sistema-nervoso","sistema-esqueletico","sistema-muscular","sistema-respiratorio","sistema-digestorio",
       "sistema-urinario","sistema-reprodutor","sistema-endocrino","sistema-imunologico","sistema-tegumentar"]
SIS_IMG = {"sistema-cardiovascular":"sistema-cardiovascular-aD75o38P.webp","sistema-nervoso":"sistema-nervoso-Clne6RFE.webp",
 "sistema-esqueletico":"sistema-esqueletico-CKraqbI5.webp","sistema-muscular":"sistema-muscular-8Aub_x2B.webp",
 "sistema-respiratorio":"sistema-respiratorio-CrMiojNd.webp","sistema-digestorio":"sistema-digestorio-BFGutJhq.webp",
 "sistema-urinario":"sistema-urinario-wlFHTBbZ.webp","sistema-reprodutor":"sistema-reprodutor-CC4glg3a.webp",
 "sistema-endocrino":"sistema-endocrino-PNCY5k2c.webp","sistema-imunologico":"sistema-imunologico-Cvzei3v8.webp",
 "sistema-tegumentar":"sistema-tegumentar-CcZrxu0D.webp"}
# grupos e subgrupos exatamente como no bundle público /explorar
G = [
 ("sistemas","Sistemas","🫀","sistemas-CnYj2u-y.webp","Cardiovascular, nervoso, esquelético e mais",[("Sistemas do corpo humano",SIS)]),
 ("citologia","Citologia","🔬","citologia-Bsr3nmbW.webp","Células, organelas e estruturas",[
   ("Organização celular",["celula-bacteriana","celula-animal","celula-vegetal","celula-procarionte","celula-eucarionte"]),
   ("Organelas",["nucleo","mitocondria","ribossomo","complexo-de-golgi","reticulo-endoplasmatico","lisossomo","peroxissomo"]),
   ("Estruturas celulares",["membrana-plasmatica","parede-celular","citoplasma","citoesqueleto"])]),
 ("histologia","Histologia","🧫","histologia-DTyZJWV9.webp","Tecidos animais e vegetais",[
   ("Tecidos animais",["tecido-epitelial","tecido-conjuntivo","tecido-adiposo","tecido-cartilaginoso","tecido-osseo","sangue","tecido-muscular","tecido-nervoso"]),
   ("Tecidos vegetais",["meristema","parenquima","colenquima","esclerenquima","xilema","floema","tecidos-vegetais"])]),
 ("genetica","Genética","🧬","genetica-qaF1MB28.webp","DNA, RNA e hereditariedade",[
   ("Material genético",["dna","rna","cromossomo","gene"]),("Divisão celular",["mitose","meiose"]),
   ("Hereditariedade",["dominancia","recessividade","cruzamentos","heranca-ligada-ao-sexo","cariotipo","mutacao"])]),
 ("embriologia","Embriologia","👶","embriologia-BccaQCoM.webp","Desenvolvimento embrionário",[
   ("Desenvolvimento inicial",["zigoto","morula","blastula","gastrula","neurula"]),
   ("Formação embrionária",["folhetos-germinativos","organogenese"]),
   ("Anexos embrionários",["amnio","corio","alantoide","saco-vitelino","placenta","anexos-embrionarios"])]),
 ("botanica","Botânica","🌿","botanica-BDGK0Hey.webp","Plantas e fisiologia vegetal",[
   ("Estruturas vegetais",["raiz","caule","folha","flor","fruto","semente"]),("Fisiologia vegetal",["fotossintese","transpiracao"])]),
 ("zoologia","Zoologia","🦎","zoologia-BPocCVIx.webp","Invertebrados e vertebrados",[
   ("Invertebrados",["poriferos","cnidarios","platelmintos","nematodeos","aneliedeos","moluscos","artropodes"]),
   ("Vertebrados",["cordados","peixes","anfibios","repteis","aves","mamiferos"])]),
 ("microbiologia","Microbiologia","🦠","microbiologia-D8hAFuuT.webp","Vírus, bactérias, fungos e protozoários",[
   ("Vírus",["virus","bacteriofago","estrutura-viral"]),("Bactérias",["bacteria","archaea","celula-bacteriana"]),
   ("Fungos",["fungo","levedura","hifas","micelio"]),("Protozoários",["protozoario","ameba","paramecio","alga-unicelular"])]),
]
NOTE = "o site exige login para abrir os modelos"
cats = []
for gid, label, icon, gimg, desc, subs in G:
    items = [{"t": f"{label} – visão geral", "sub": desc, "img": B+gimg, "url": HOME, "over": True}]
    seen = set()
    for st, slugs in subs:
        for s in slugs:
            src = (B+SIS_IMG[s]) if s in SIS_IMG else (("https://bioresumido.com"+IMG[s]) if s in IMG else None)
            if not src or s in seen or (gid != "citologia" and s == "celula-bacteriana"):
                continue
            seen.add(s)
            items.append({"t": NOME[s], "sub": st, "img": src, "url": HOME})
    cats.append({"slug": "br-"+gid, "label": label, "icon": icon, "desc": desc, "items": items})
json.dump({"site": HOME, "note": NOTE, "fonte": "https://bioresumido.com/explorar (bundle público)", "cats": cats},
          open(D/'data/bioresumido.json', 'w'), ensure_ascii=False, indent=1)
print('bioresumido', [(c['label'], len(c['items'])) for c in cats], sum(len(c['items']) for c in cats))

# ---------- Material de apoio por temas ----------
import re
S = json.load(open(D/'data/samflix.json'))
links = [l for l in S['links'] if 'bioresumido' not in (l.get('url') or '')]
by = {c['slug']: c for c in S['cats']}
def pl(slug, t):
    c = by[slug]
    return {"t": t, "sub": f"{len(c['videos'])} aulas · playlist no YouTube", "img": f"https://i.ytimg.com/vi/{c['videos'][0]['id']}/mqdefault.jpg",
            "url": f"https://www.youtube.com/playlist?list={c['playlist']}", "icon": c['icon']}
grupos = []
grupos.append({"slug":"apoio-series","label":"Playlists por série","icon":"🎓","desc":"aulas longas de Biologia organizadas por ano","items":[
  pl('medio-longas','Biologia Ensino Médio – Aulas Longas (40 min+)'), pl('primeiro-ano-longas','Biologia Primeiro Ano – Aulas Longas (40 min+)'),
  pl('segundo-ano-longas','Biologia Segundo Ano – Aulas Longas'), pl('terceiro-ano-longas','Biologia Terceiro Ano – Aulas Longas')]})
BLOG = "https://leumasrock.blogspot.com/"
posts = json.load(open(D/'data/blog_posts.json'))
def em(t):
    m = re.match(r'^([^\w\s]+)\s*', t)
    return (m.group(1).strip() if m else '📝'), (t[m.end():] if m else t).strip()
bitems = [{"t": "Biologia com o Prof. Samuel (blog)", "sub": "página inicial do blog", "url": BLOG, "icon": "🌿"}]
for p in posts:
    ic, tt = em(p['t'])
    if tt.endswith('🌿'): tt, ic = tt[:-1].strip(), '🌿'
    bitems.append({"t": tt, "sub": "post no blog", "url": p['url'], "icon": ic})
grupos.append({"slug":"apoio-blog","label":"Blog do professor","icon":"📝","desc":"leumasrock.blogspot.com · resumos e playlists comentadas","items":bitems})
def item(l, sub):
    return {"t": l['label'], "sub": l.get('desc') or sub, "url": l['url'], "icon": l.get('icon') or '🔗'}
nb = [item(l,'Notebook (NotebookLM)') for l in links if l['section']=='notebooks']
AULAS = re.compile(r'aulas|atividades|material de biologia', re.I)
pastas = [item(l,'Pasta no Google Drive') for l in links if l['section']!='notebooks' and AULAS.search(l['label'])]
outros = [item(l,'Pasta no Google Drive') for l in links if l['section']!='notebooks' and not AULAS.search(l['label'])]
grupos.append({"slug":"apoio-notebooks","label":"Notebooks de estudo (NotebookLM)","icon":"📓","desc":"por série e por tema","items":nb})
grupos.append({"slug":"apoio-pastas","label":"Pastas de aulas e atividades","icon":"📁","desc":"Google Drive","items":pastas})
grupos.append({"slug":"apoio-outros","label":"Outros recursos","icon":"🧰","desc":"apresentações, imagens e livros (Google Drive)","items":outros})
assert len(nb)+len(pastas)+len(outros)==len(links)
json.dump(grupos, open(D/'data/apoio.json','w'), ensure_ascii=False, indent=1)
print('apoio', [(g['label'], len(g['items'])) for g in grupos])
