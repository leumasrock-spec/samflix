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
 ("PLQp8E3i-WgS0","primeiro-ano-longas","Biologia Primeiro Ano – Aulas Longas (40 min+)","📘","Samuel Rocha"),
 ("PLfLQNEbzMRss","segundo-ano-longas","Biologia Segundo Ano – Aulas Longas","📗","Samuel Rocha"),
 ("PLeoquCMS-lsw","discovery","Canal Discovery","📺","Samuel Rocha"),
 ("PLfya8PnF3c4Y","animais","Animais exóticos","🦎","Samuel Rocha"),
 ("PLPIoLgkWJ_0I","culturas","Cultura e povos do mundo","🌍","Samuel Rocha"),
 ("PLYVSodBzQ5vo","leis","Leis Ambientais – Estudo","⚖️","Samuel Rocha"),
 ("PLHtEsGd9bQgT8ktUG9k5GMpDZmHE4DNNp","fiscal","Fiscal Ambiental","🌳","Luanda Medeiros"),
 ("PL_3Omi8Qsh0Uj03F2onoo2cjhUF7bteZi","direito","Direito Ambiental","🏛️","Supremo"),
]
out=[]
for pid,slug,label,icon,owner in cats:
    d=json.load(open(f'/tmp/pl_{pid}.json'))
    vids=[{"id":e["id"],"t":e["title"],"c":e.get("channel") or ""} for e in d["entries"] if e.get("title") and not SKIP_TITLE.match(e["title"])]
    out.append({"slug":slug,"label":label,"icon":icon,"owner":owner,"playlist":pid,"orig":d["title"],"videos":vids})
    print(label,len(vids))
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
links.insert(0, {
    "section": "site",
    "label": "BioResumido 3D - Biologia",
    "icon": "🧫",
    "url": "https://bioresumido.com/",
    "desc": "Todos os modelos biológicos em 3D (citologia, vírus, histologia e mais) · o site exige login para abrir os modelos",
})
json.dump({"cats":out,"links":links},open('data/samflix.json','w'),ensure_ascii=False,indent=1)
print('links', len(links))
