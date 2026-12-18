# Tarefa: subir e agendar 12 vídeos no YouTube Studio (série dos soldados)

Suba e agende 12 vídeos no canal "Fé em Fatos" (@feemfatos-br, id UCiJSllQhjklOnVJm_OXfLZQ, conta Google biblicashistorias54@gmail.com) pelo YouTube Studio, usando o navegador do app (built-in browser). Depois, ligue o "Vídeo relacionado" dos Shorts. Todos são da série "Os Soldados que Crucificaram Jesus".

## 1) Antes de começar
- Abra https://studio.youtube.com e confira se está no canal Fé em Fatos. Se não estiver, troque pelo avatar > Mudar de conta > Fé em Fatos.
- Em Conteúdo, veja se algum dos títulos abaixo já existe. Se existir, não suba de novo: pode ter sido enviado por outra tentativa automática.

## 2) Onde estão os arquivos e os dados
- Vídeos: https://raw.githubusercontent.com/LeandroSouza82/fe-em-fatos-videos/main/<nome>.mp4 (nomes: ep15, ep16, t03, t06, t07, t08, t09, t10, t11, t12, t13, t14)
- Thumbnails dos longos: https://raw.githubusercontent.com/LeandroSouza82/fe-em-fatos-videos/main/ep15-thumb.jpg e .../main/ep16-thumb.jpg
- Títulos, descrições, datas e tags: https://raw.githubusercontent.com/LeandroSouza82/fe-em-fatos-videos/pipeline/pipeline/fila_uploads_soldados.json (o item "s07" já foi enviado, pule).
- Para colocar o arquivo no Studio: abra a tela de upload, sobrescreva HTMLInputElement.prototype.click para preencher o input[type=file] com o fetch da URL raw (File + DataTransfer) e dispare "change".

## 3) Como preencher cada vídeo
- Título e descrição: os do JSON. Nos Shorts, a descrição começa com "▶ Vídeo completo: https://youtu.be/<id do longo>" e termina com "🎨 Imagens criadas com IA." e "#shorts #biblia #jesus #curiosidadesbiblicas". Nos longos, a descrição do JSON e, no fim, "Inscreva-se no Fé em Fatos e ative o sininho." e "🎨 Imagens criadas com IA.".
- Na Parte 4 (ep16), a descrição precisa ter o link da Parte 3 (trocar {ep15}) e os capítulos (trocar {cap}): 0:00 Abertura / 0:04 Pagos para vigiar, pagos para mentir / 0:21 O pedido a Pilatos / 0:47 Vigiem como entenderem / 1:08 O selo / 1:34 O túmulo / 1:50 O terremoto / 2:07 Como mortos / 2:25 A pedra e o túmulo vazio / 2:47 O relatório / 3:02 O suborno e o furo da mentira / 3:35 Fim da série.
- "Não, não é conteúdo para crianças".
- Playlists: "Os Soldados que Crucificaram Jesus" e "Milagres e Ensinos de Jesus".
- Visibilidade: Programar, fuso "(GMT-03:00)" de Brasília.
- Thumbnail personalizada só nos dois longos.

## 4) Ordem e datas (horário de Brasília)
Suba primeiro os dois longos, para ter os IDs que vão nos Shorts:
- ep15 "O que os soldados fizeram com Jesus na cruz? (e o que a Bíblia não conta)" > 12/01/2027 18:45
- ep16 "Os guardas do túmulo: o que eles viram na manhã da ressurreição?" > 15/01/2027 18:45

Depois os Shorts, todos às 12:00:
- t03 09/01 (link: https://youtu.be/MVOkx4G_PTY)
- t06 10/01 e t07 11/01 (link: https://youtu.be/f-1J2X-KTeg)
- t08 12/01, t09 13/01, t10 14/01 e t13 17/01 (link: id da ep15)
- t11 15/01, t12 16/01 e t14 18/01 (link: id da ep16)

## 5) Vídeo relacionado dos Shorts
Caminho: Studio > Conteúdo > Shorts > abrir o Short > Detalhes > "Vídeo relacionado" > escolher o longo > Salvar. Só funciona quando o longo já está público. Ligue agora os que já dá:
- "Por que a mulher de Ló virou estátua de sal?" (as duas versões) e "Por que Jesus mandou lembrar da mulher de Ló?" > "Mulher de Ló: por que Jesus mandou lembrar dela?"
- "Anjos caídos presos em correntes?" e "4 anjos presos no Rio Eufrates" > "Quem são os 4 anjos presos no Rio Eufrates?"
- "Por que ninguém conseguia prender esse homem?" > "Endemoniado Gadareno"
- "Gigantes antes do dilúvio? Quem eram os nefilins" > "Nefilins: quem eram os gigantes da Bíblia"
- "O que Deus disse na Torre de Babel?" > "Torre de Babel: o que Deus disse naquele dia?"
- "O anjo com a espada sobre Jerusalém", "Como Jerusalém escapou de um exército invencível?", "O anjo que matou 185 mil soldados" e "O destruidor que passou pelo Egito" > "Os anjos que destruíram"
- "O anjo caído preso sob as pedras no deserto" > "Azazel: o anjo caído"
- "O que os anjos viram em Sodoma naquela noite?" > "O que os anjos viram em Sodoma antes do fogo cair?"
- "O ano novo da Bíblia não começava em janeiro" > "Moisés contra o Faraó"
- Se "Onde está a Arca da Aliança?" já estiver público: "A Arca da Aliança sumiu?", "O ídolo caiu sozinho diante da Arca" e "Ele só tocou na Arca da Aliança… e morreu" > esse vídeo.

## 6) No final
- Confira em Conteúdo que os 12 estão "Programados" nas datas certas e marcados como "não é para crianças".
- Escreva a lista com título, ID e data de cada vídeo enviado (e, se puder, grave no historico.md do branch pipeline).
- Não apague nenhum vídeo. Se algo der erro, pare e avise.
