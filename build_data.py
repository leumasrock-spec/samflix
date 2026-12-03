#!/usr/bin/env python3
"""Gera data/samflix.json a partir dos JSONs do yt-dlp em /tmp/pl_<id>.json (yt-dlp --extractor-args youtube:lang=pt --flat-playlist -J)."""
import json, re
# Só ignora placeholders do yt-dlp ([Private video], [Deleted video], ...), não títulos reais como "[Resumo] ..."
SKIP_TITLE = re.compile(r'^\[(Private|Deleted|Unavailable|Blocked).*\]$', re.I)
# Material de apoio que o professor pediu para tirar do site
HIDE_LINK = re.compile(
    r'ifa|projeto integrador|provas e avalia|planejamento escolar|plano mensal|plano anual',
    re.I,
)
cats=[
 ("PLiefZK1VyHwCDOau6tEvwgPH8ijgRljnr","celula","Biologia – Estrutura Celular","🔬","Samuel Rocha"),
 ("PLiefZK1VyHwDGoUTU4kvmH3WFhFs4lTfN","genetica","Genética","🧬","Samuel Rocha"),
 ("PLEQBXs2MZBrY","evolucao","Evolução das Espécies","🦕","Samuel Rocha"),
 ("PLQ_N0msRRr9o","corpo","Sistemas do Corpo","🫀","Samuel Rocha"),
 ("PLC8Licfb4CyU","ciencias","Ciências","🌱","Samuel Rocha"),
 ("PLiefZK1VyHwC3VOExpnsXE5Ij37Ok1Aad","quimica","Ciência – Química 9º ano","⚗️","Samuel Rocha"),
 ("PLiefZK1VyHwARTDaNz9_IoeRVpHeAEBhd","periodica","Ciências – Tabela periódica","🧪","Samuel Rocha"),
 ("PLIMhX7GUY0ZI","medio-longas","Biologia Ensino Médio – Aulas Longas (40 min+)","🎓","Samuel Rocha"),
 ("PLQp8E3i-WgS0","primeiro-ano-longas","Biologia Primeiro Ano – Aulas Longas","📘","Samuel Rocha"),
 ("PLfLQNEbzMRss","segundo-ano-longas","Biologia Segundo Ano – Aulas Longas","📗","Samuel Rocha"),
 ("PLSuISMS9vuL8","terceiro-ano-longas","Biologia Terceiro Ano – Aulas Longas","📙","Samuel Rocha"),
 ("PLfya8PnF3c4Y","animais","Animais exóticos","🦎","Samuel Rocha"),
 ("PLPIoLgkWJ_0I","culturas","Cultura e povos do mundo","🌍","Samuel Rocha"),
 ("PLYVSodBzQ5vo","leis","Leis Ambientais – Estudo","⚖️","Samuel Rocha"),
 ("PLHtEsGd9bQgT8ktUG9k5GMpDZmHE4DNNp","fiscal","Fiscal Ambiental","🌳","Luanda Medeiros"),
 ("PL_3Omi8Qsh0Uj03F2onoo2cjhUF7bteZi","direito","Direito Ambiental","🏛️","Supremo"),
]
# resumo curto exibido sob o título (só onde definido)
DESC={'primeiro-ano-longas':'32 aulas: citologia (tipos celulares, membrana plasmática, organelas), bioquímica e metabolismo (fotossíntese, respiração celular, fermentação), divisão celular (mitose e meiose), embriologia e fisiologia humana (digestório, excretor, nervoso, endócrino, respiratório, circulatório, reprodutor e homeostase), ISTs, métodos contraceptivos e alimentação saudável.',
 'segundo-ano-longas':'32 aulas: taxonomia, vírus e reinos (Monera, Protista, Fungi), zoologia (invertebrados, de poríferos a equinodermos, e vertebrados), botânica (grupos vegetais, angiospermas, histologia e fisiologia vegetal), histologia humana (epitelial, conjuntivo, muscular, nervoso), sistemas imunológico, linfático, circulatório, esquelético e muscular, e espécies exóticas invasoras.',
 "terceiro-ano-longas":'32 aulas, 2 por tema, com prioridade para ecologia: núcleo e divisão celular, reprodução humana, genética (Mendel, heredograma, heranças sexuais, grupos sanguíneos, biotecnologia), evolução e especiação, e ecologia (fluxo de energia, ciclos biogeoquímicos, relações ecológicas, unidades de conservação, mudanças climáticas).'}
def fmt(s):
    s=int(s or 0); h,m,sec=s//3600,(s%3600)//60,s%60
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"
DUR={"primeiro-ano-longas","segundo-ano-longas","terceiro-ano-longas"}  # categorias que mostram a duração no card
out=[]
for pid,slug,label,icon,owner in cats:
    d=json.load(open(f'/tmp/pl_{pid}.json'))
    vids=[{"id":e["id"],"t":e["title"],"c":e.get("channel") or ""} for e in d["entries"] if e.get("title") and not SKIP_TITLE.match(e["title"])]
    if slug in DUR:
        dd={e["id"]:e.get("duration") for e in d["entries"]}
        for v in vids:
            if dd.get(v["id"]): v["d"]=fmt(dd[v["id"]])
    cat={"slug":slug,"label":label,"icon":icon,"owner":owner,"playlist":pid,"orig":d["title"],"videos":vids}
    if slug in DESC: cat["desc"]=DESC[slug]
    out.append(cat)
    print(label,len(vids))
# Playlist "Curiosidades Mundiais" (CSV verificado; yt-dlp às vezes não lista os itens)
_cm=json.load(open('data/curiosidades_mundiais.json'))
# insere após o 3º ano, se existir
_ix=next((i for i,c in enumerate(out) if c['slug']=='terceiro-ano-longas'), len(out)-1)
out.insert(_ix+1, _cm)
print(_cm['label'], len(_cm['videos']))
# Canal Discovery: 24 vídeos verificados dos canais oficiais (não usar a playlist antiga)
_disc=json.load(open('data/discovery.json'))
_ix=next((i for i,c in enumerate(out) if c['slug']=='curiosidades-mundiais'), _ix)
out.insert(_ix+1, _disc)
print(_disc['label'], len(_disc['videos']))
# Playlist completa antiga do Canal Discovery (140 vídeos, PLeoquCMS-lsw)
_disc_pl=json.load(open('data/discovery_playlist.json'))
_ix=next((i for i,c in enumerate(out) if c['slug']=='discovery'), _ix)
out.insert(_ix+1, _disc_pl)
print(_disc_pl['label'], len(_disc_pl['videos']))
out.append({"slug":"saneamento","label":"Saneamento – vídeos de referência","icon":"💧","owner":"Drive: videos.txt","playlist":None,"orig":"videos.txt",
 "videos":[{"id":"OzS8VZS3Axs","t":"Sistema de Abastecimento de Água para iniciantes","c":"Trecos de Engenharia"},
  {"id":"Cse-8p1R6Cs","t":"Episódio #2 – Tipos de reservatórios","c":"Eng. Aldo Gaiotto"},
  {"id":"f61JxBM8wrY","t":"Estação de Tratamento de Esgoto – Como funciona","c":"ITEC CURSOS"}]})
links=[]
for l in json.load(open('/workspace/acesso-pdf/links.json')):
    if l['section'] in ('self','sunflix','samflix'):
        continue
    if HIDE_LINK.search(l.get('label') or ''):
        print('oculto:', l['label'])
        continue
    links.append(l)
# BioResumido 3D agora é seção própria (build_extras.py)
json.dump({"cats":out,"links":links},open('data/samflix.json','w'),ensure_ascii=False,indent=1)
print('links', len(links))
