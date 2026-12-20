# Fé em Fatos: como produzir e agendar os vídeos

Canal: Fé em Fatos, @feemfatos-br, id UCiJSllQhjklOnVJm_OXfLZQ. A conta do Google é biblicashistorias54@gmail.com.
Formato: imagens com movimento (Ken Burns), narração em pt-BR, legendas, vinheta, inscreva-se animado e trilha original. Shorts e Reels são verticais.

Este branch (`pipeline`) guarda o código e os assets. O branch `main` serve só de hospedagem temporária para os uploads e deve ficar só com o README.

## Preparar o ambiente
```
git clone -b pipeline https://github.com/LeandroSouza82/fe-em-fatos-videos /home/claude/fe-em-fatos-src
mkdir -p /home/claude/fe-em-fatos && cp -r /home/claude/fe-em-fatos-src/{pipeline,brand,uso_voz.json} /home/claude/fe-em-fatos/
pip install --break-system-packages pillow numpy   # se faltar
```
- Chave da voz Google: arquivo privado no Drive "Fe em Fatos - chave voz Google (privado, nao compartilhar)", id `15J2Y78vkAuLC0tF-P5l7dTTIJ-z0sQrR`. Leia pelo conector do Google Drive e grave em `/home/claude/.secrets/google_tts_key` (chmod 600). A chave nunca aparece no chat e nunca vai para o git.
- As fontes vêm do pacote google-fonts do sistema (veja os caminhos em `config.py`). Se não existirem, ajuste `config.py`.
- Se `brand/` faltar, gere com `python3 brand_vinheta.py` e `python3 subscribe_overlay.py`.

## Trava da voz
- `usage_guard.py` bloqueia ao passar de 900 mil caracteres no mês. O plano grátis é 1 milhão.
- Ao final de cada execução, faça commit e push do `uso_voz.json` atualizado no branch `pipeline`.

## Análise do nicho antes de cada roteiro (regra permanente do Leandro, 14/12/2026)
Antes de escolher o tema e escrever QUALQUER roteiro (longo ou Short), analise o que está dando views em outros canais bíblicos:
1. Use a skill `analise-canais-biblicos` se estiver disponível. Senão, pela API: `search?q=<termos do nicho: anjos, profecias, curiosidades da bíblia, histórias bíblicas, personagens>&type=video&order=viewCount&regionCode=BR&relevanceLanguage=pt&publishedAfter=<últimos 30 a 90 dias>` e `videos?part=statistics,contentDetails` dos resultados; para canais pequenos, compare views com inscritos (`channels?part=statistics`).
2. Anote os 5 a 10 vídeos de mais views (título, canal, views, views/dia, duração, se é Short) e QUAL HISTÓRIA ou pergunta cada um conta.
3. Use como referência: prefira histórias e perguntas que estão dando muita view e que o Fé em Fatos ainda não fez; copie o padrão (gancho, tipo de título, duração, estilo de thumbnail), nunca o texto, o título exato ou as imagens.
4. Registre o resumo no `historico.md`, seção "Análise do nicho", com a data, e diga no roteiro qual vídeo de referência inspirou o tema.

## Regras de título e tema (decisão do Leandro em 20/12/2026, depois da queda de views de 16 a 19/12)
Dados: os Shorts que passaram de 500 views tinham pergunta concreta com número ou resposta surpreendente (Noé "não foram 40 dias" 1.436; 4 anjos 1.251; Golias "2 ou 3 metros" 813; 12 apóstolos "a Bíblia só conta 2" 919; 185 mil soldados 739) e foram salvos 4 a 6 vezes cada. Os de título vago ("O que Deus disse em Babel?" 172, "O que Davi viu" 233, "A Arca sumiu?" 35) foram salvos 0 ou 1 vez.
1. **Título e gancho sempre concretos:** número, nome do personagem ou contradição ("A Bíblia tem duas respostas", "Não foram 40 dias", "Uzá só tocou na Arca… e morreu"). Proibido título que só sugere mistério sem dizer o que a pessoa vai descobrir ("O que ele viu", "Ele construiu…", "Um soldado disse primeiro"). Teste: lendo só o título, dá para saber de quem e do que é a história? Se não, reescreva. Todo número do título precisa estar na Bíblia e citado na descrição.
2. **Continuações dos temas que já deram certo** entram antes de temas novos: perguntas com número (Jonas: quantos dias no peixe; Matusalém: 969 anos; Caim: com quem casou; Golias; Noé), listas ("como morreu cada…", "os 12…") e anjos com número (os 4 anjos do Eufrates, os 7 anjos das trombetas, os 185 mil).
3. **Preferir o Short médio (40 a 60 s) com lista ou número:** traz mais inscritos e mais salvamentos. O curto (20 a 30 s) fica para histórias de uma cena só. A alternância curto/médio continua só até a comparação de 27/12.
4. **Pedir para salvar:** na última cena dos longos e no fim dos Shorts de lista, uma frase curta ("Salve para consultar depois" / "Salve para mostrar no estudo bíblico"), sem substituir o "Inscreva-se".
5. Em toda execução, antes de produzir, revise também os títulos dos Shorts JÁ agendados que ainda não saíram e reescreva os vagos (videos.update com part=snippet, mantendo descrição, tags, categoria e idiomas).
6. Na revisão de desempenho, anote também os salvamentos (`videosAddedToPlaylists`) e os compartilhamentos (`shares`) por vídeo.

## Vídeo longo (4 a 5 min)
1. Escreva `epNN-tema/roteiro.md` com cerca de 11 cenas, cada uma no formato `## Cena NN — Título`, com 550 a 750 palavras no total:
   - Gancho forte na cena 1, prometendo uma resposta no final.
   - Fatos bíblicos corretos, com referências.
   - Diga quando algo é interpretação ou tradição.
   - Cena final com "inscreva-se no canal e ative o sininho".
2. `python3 make_narration.py <ep>` gera a voz (Chirp3-HD-Fenrir) e o `cenas.json`.
3. Imagens com o Canva generate-image, em LANDSCAPE_16_9, de 8 a 10 por episódio, no estilo "epic biblical painting realism", sem texto.
   - Para ter resolução cheia, insira as imagens no design `DAHdLk4nCHs`: read-design com open_transaction, edit-design com add_page 1920x1080 e insert_fill em cada página, depois commit.
   - Exporte com export-design jpg, width 1920, só as páginas novas, e baixe com curl para `ep/img/ia1.jpg ...`.
4. `plano.json` diz quais imagens entram em cada cena: `{"1":["ia1","ia4"], "3":["ia3",{"text":"...","sub":"Gênesis 11:3","bg":"ia3"}], ...}`.
5. `python3 assemble.py <ep>` faz o render (cerca de 6 min) e gera `<ep>/<ep>.mp4`, que deve ficar abaixo de 100 MB.
6. Thumbnail: `thumbnail.make(bg, ep/thumb.jpg, ["LINHA 1","LINHA 2","LINHA 3"], ["#FFFFFF","#FFFFFF","#FFD700"], "left", "TAG")`.
   - Impacto (obrigatório): depois do make, `thumbnail_impact.apply(thumb, out, circle=(cx,cy,rx,ry), arrow=((x0,y0),(x1,y1)))` com círculo e/ou seta vermelha no detalhe misterioso da imagem. Nunca sobre o texto. Confira olhando a imagem.
   - Inspiração: antes de escolher título e texto da thumbnail, faça `search?q=<tema>&type=video&order=viewCount&regionCode=BR&relevanceLanguage=pt` pela API e use o padrão dos mais vistos (palavra-chave no começo, pergunta curiosa), sem copiar.
   - Teste A/B (obrigatório nos longos): faça uma thumbnail B diferente; no Studio, Detalhes → Thumbnail → A/B Testing → Thumbnail only → Add thumbnail (sobrescreva HTMLInputElement.prototype.click para entregar o arquivo) → Set test → Save. Só roda depois que o vídeo fica público.
   - Lista de personagens: `thumbnail_grid.make(cells, out, ["COMO","MORRERAM?"])` faz a grade com nomes.
7. Confira os quadros antes de subir, com `ffmpeg select` + `tile`.

## Short (vertical) — PADRÃO ATUAL, decisão do Leandro em 13/12/2026: ALTERNAR curto e médio
- **Alternância (teste):** um dia o Short **curto** (~20 a 30 s: clipe(s) animado(s) + `reel_finish.py`, seção "Short animado curto" abaixo), no outro o Short **médio** (40 a 60 s, formato abaixo). Siga a ordem da grade: se o último Short agendado foi curto, o próximo é médio, e vice-versa. No `historico.md`, marque cada Short como "curto" ou "médio".
- **Revisão:** a cada execução, compare na seção "Desempenho" curtos x médios (views, % assistido, inscritos ganhos, cliques para o longo). Depois de ~2 semanas (a partir de 27/12/2026) proponha ao Leandro ficar com o melhor ou manter a mistura. O YouTube não tem duração mínima para Shorts (máximo 3 min; acima de 1 min, qualquer reivindicação de Content ID bloqueia o Short).

### Short médio
- **Duração:** 40 a 60 segundos.
- **Visual:** **2 clipes animados no começo** (Canva create-video h3max ou Dreamina, 9:16, ~5 a 15 s cada, com ação de verdade), seguidos de 5 a 7 imagens com movimento (zoom/deslize) do episódio. Os clipes vêm sempre primeiro: são o gancho.
- **Texto:** 110 a 140 palavras, gancho na 1ª frase, "Inscreva-se no Fé em Fatos." no meio, terminando com chamada para o vídeo completo.
- **Montagem:** `shorts/sNN-tema/spec.json` com `headline`, `text` e `shots`; os clipes entram como `{"img": "shorts/sNN-tema/clipA.mp4", "w": 2}` (o `w` dá mais tempo de tela) e as imagens como antes. `python3 short_assemble.py <pasta absoluta>` faz narração Fenrir frase a frase, legendas, trilha, inscreva-se animado e desacelera/faz ida e volta nos clipes se precisar. Exemplo: `exemplos/s13-magos`.
- O formato abaixo (só clipe animado + `reel_finish.py`, ~20 s) fica como reserva.

## Short animado curto (reserva) — decisão de 11/12/2026: animado no Canva
- **Shorts e Reels são sempre vídeo animado do Canva** (como na seção Reel abaixo): 1 clipe de 15 s (Short de cerca de 20 s com o encerramento do `reel_finish.py`) ou 2 clipes emendados quando a história pedir (até cerca de 35 s). As imagens com zoom e deslize (Ken Burns) ficam **só nos vídeos longos**.
- O Short divulga um vídeo longo: o gancho é uma pergunta do episódio, e o final manda para o vídeo completo. O Reel é uma curiosidade solta, cuja resposta está num longo já publicado.
- Para 2 clipes, gere os dois com a mesma referência de personagem ou cena (`canva_asset`), emende com `ffmpeg concat` e rode o `reel_finish.py` no resultado.
- Loop: quando der, termine o último plano numa imagem parecida com o primeiro e corte o encerramento; não é obrigatório nos animados.
- O método antigo, abaixo, fica só como reserva (por exemplo, se o limite de IA do Canva acabar).

### Reserva: Short com imagens (cerca de 45 s)
- `shorts/sNN-tema/spec.json` tem `headline` (use `\\N` para quebrar linha), `text` (110 a 130 palavras, com gancho e terminando em "Inscreva-se no Fé em Fatos.") e `shots` (12 entradas `{img, motion: zoom|pan_r|zoom_out|pan_l, focus 0-1}`) com imagens do episódio.
- `python3 short_assemble.py <pasta>` (passe o caminho absoluto da pasta)

### Short/Reel sempre leva ao vídeo longo (obrigatório)
- A descrição começa com `▶ Vídeo completo: https://youtu.be/<id do longo>` (no Reel: `▶ A resposta completa: ...`). O longo é publicado antes do Short/Reel.
- Depois de subir, ligue o "Vídeo relacionado" do Short ao longo no YouTube Studio (navegador). Pela API não dá; se o navegador não estiver disponível, liste para o Leandro.
- Publique pelo canal um comentário no Short/Reel chamando para o vídeo completo.

### Loop (obrigatório em Shorts e Reels)
- Coloque `"loop": true` no spec.json. O `short_loop.py` tira quase todo o silêncio do começo e do fim, troca o último plano pelo inverso do primeiro (termina no mesmo quadro em que o vídeo começa) e emenda o fim da trilha no começo, sem fade.
- O texto precisa ajudar: a última frase fica incompleta e continua na primeira (ex.: fim "Antes disso, por anos," → começo "Ninguém conseguia prender esse homem."). Nada de "tchau" ou CTA no último segundo: o "Inscreva-se no Fé em Fatos" vai no meio do texto.
- Confira a emenda: compare o último quadro com o primeiro e veja a sequência de quadros (`fps=1/4,tile=6x2`).
- Exemplos: `exemplos/s05-gadareno` e `exemplos/s06-moises`.

## Reel animado (cerca de 20 s), o formato que mais deu views
- **Decisão do Leandro (11/12/2026):** os Reels são sempre vídeo animado do Canva, com movimento de verdade em todos os planos (pessoas andando, correntes se quebrando, fogo, água abrindo, poeira, multidões). Nada de imagem parada nem de apresentador falando para a câmera. Imagens com zoom e deslize (Ken Burns) ficam só para os vídeos longos; Shorts também são animados.
- No storyboard, cada plano tem uma ação física visível com começo e fim (ex.: "as correntes se partem e caem no chão", "a multidão atravessa o mar aberto"), de 3 a 4 planos em 15 s, e a câmera sempre em movimento leve.
- Gere com o Canva create-video:
  - production_guide `generic`, engine `h3max`, 9:16, 15 s, 768p;
  - voice-over em pt-BR, com a voz grave de narrador;
  - até 40 palavras, e a última fala termina 3 s antes do fim;
  - final com uma pergunta que faz a pessoa buscar a resposta no canal;
  - sem texto na imagem.
- Baixe o preview_url para `reels/rNN/clip.mp4` e crie o `spec.json` com `headline` e `end_lines` `["PERGUNTA?","A RESPOSTA ESTÁ\\NNO CANAL"]`.
- `python3 reel_finish.py <pasta>` adiciona o título, o encerramento e o inscreva-se.
- A resposta tem que existir num vídeo longo já publicado ou agendado antes do Reel.

## Hospedagem temporária e upload
1. Copie os mp4/jpg para o clone do repositório, faça commit e `git push -f origin HEAD:main`. A URL fica `https://raw.githubusercontent.com/LeandroSouza82/fe-em-fatos-videos/main/<arquivo>`.
2. Caminho preferido, o YouTube Studio no navegador do app (built-in browser), logado na conta do canal:
   - Abra `https://studio.youtube.com/channel/UCiJSllQhjklOnVJm_OXfLZQ/videos/upload?d=ud`.
   - Com javascript_tool, faça `fetch` da URL raw, crie um `File`, coloque no `input[type=file]` via DataTransfer e dispare `change`.
   - Título e descrição: foque `#title-textarea #textbox` / `#description-textarea #textbox`, depois `execCommand('selectAll')` e `execCommand('insertText')`.
   - Thumbnail: `input#file-loader` (accept image).
   - Marque `tp-yt-paper-radio-button[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]`, clique `#next-button` 3 vezes e depois `#schedule-radio-button`.
   - Data: clique no seletor de data, selecione o campo do topo e digite "Dec 16, 2026" + Enter.
   - Fuso: botão Time zone, primeira opção "(GMT-0300) Local Time".
   - Hora: clique no campo, Ctrl+A, digite "6:45 PM" + Enter, e confira o valor do input.
   - Clique `#done-button`. Se aparecer "Got it", clique também.
   - O navegador do app (built-in browser) está logado na conta pessoal; troque de canal pelo avatar → Mudar de conta → Fé em Fatos (biblicashistorias54). Para escolher arquivos, sobrescreva `HTMLInputElement.prototype.click` para preencher o input com o `fetch` da URL raw e dispare `change`. Agendar: seção Schedule (expandir), data no calendário, hora "3:00 PM" + Enter, fuso "(GMT-0300) Local Time".
   - Thumbnail presa por Teste A/B (API responde "can't be set"): no Studio, menu ⋮ da miniatura → Upload file → Continue (apaga o teste antigo) → Save.
3. Alternativa, o Zapier: YouTubeV4CLIAPI `upload_video` com privacy_status private + publish_at (UTC). Tem limite de cerca de 6 uploads por dia; "throttled" significa que o limite estourou.
   - **Obrigatório depois de todo upload pelo Zapier:** ele não manda o campo "feito para crianças" e o YouTube marca o vídeo como infantil (sem comentários, sem notificações, sem Shorts no feed normal). Logo em seguida faça `PUT /youtube/v3/videos?part=status` com `{"id":..., "status":{"privacyStatus":"private","publishAt":"<o mesmo>","selfDeclaredMadeForKids":false,"embeddable":true,"publicStatsViewable":true,"license":"youtube"}}`.
   - No Studio, use sempre seletores dentro de `ytcp-uploads-dialog` (nunca `document.querySelector` solto: pode escrever no vídeo da página de fundo).
4. Confira com `youtube_make_api_get_request` em `/videos?part=status,snippet&id=...`: o status deve ser private, o publishAt o esperado e **madeForKids false**. Uma vez por semana, confira madeForKids de todos os vídeos do canal (playlist UUiJSllQhjklOnVJm_OXfLZQ).
5. Limpe o main: `git reset --hard <commit do README>` + `git push -f`. Os vídeos não podem ficar no repositório público.

## Tela final e cards (longos)
- Studio → End screen → Element: Playlist do tema, Subscribe e Video (vídeo relacionado já publicado ou que sai antes). Save.
- Studio → Cards → Playlist do tema no meio do vídeo (tempo no formato m:ss:ff), teaser até 30 caracteres. Save.
- Capítulos: recalcule pelos tempos reais (4 s de vinheta + dur + SCENE_PAD de cada cena em cenas.json).

## Datas especiais (decisão do Leandro em 14/12/2026: aproveitar sempre)
Produza o pacote do tema (longo + 2 ou 3 Shorts) para sair de 3 a 10 dias ANTES da data, quando a busca já está subindo, e um Short no próprio dia. Fatos bíblicos corretos; o que for tradição, diga que é tradição.
| Data | Ocasião | Ideias de tema |
|---|---|---|
| 24–25/12 | Natal | reis magos (feito), a estrela de Belém, por que Jesus não nasceu em 25/12, os pastores, Herodes e os inocentes |
| 31/12–1/1 | Ano Novo | promessas e recomeços na Bíblia, Lamentações 3:22-23, o ano do jubileu |
| 6/1 | Dia de Reis (Epifania) | Short dos magos, os presentes |
| 10/2/2027 | Quarta-feira de Cinzas / Quaresma | por que 40 dias, os 40 dias de Jesus no deserto, as 3 tentações |
| 21/3/2027 | Domingo de Ramos | a entrada em Jerusalém, por que um jumento (Zacarias 9:9) |
| 25–26/3/2027 | Quinta e Sexta-feira Santa | a última ceia, Judas e as 30 moedas, as 7 frases na cruz, o véu rasgado, a escuridão ao meio-dia |
| 28/3/2027 | Páscoa | o túmulo vazio, quem viu Jesus ressuscitado, a Páscoa judaica e o cordeiro |
| 9/5/2027 | Dia das Mães | Maria, Ana mãe de Samuel, Joquebede mãe de Moisés |
| 16/5/2027 | Pentecostes | as línguas de fogo, Babel x Pentecostes |
| 8/8/2027 | Dia dos Pais | Abraão e Isaque, José pai de Jesus, o filho pródigo |
| 12/12/2027 | Dia da Bíblia (2º domingo de dezembro) | como a Bíblia foi formada, os livros que ficaram de fora |
Consulte esta tabela em toda execução: se uma data estiver a menos de 3 semanas, o pacote dela tem prioridade na escolha de temas.

## Grade de horários (America/Sao_Paulo)
- Longo: 18h45, cerca de 3 por semana.
- **Short: TODO DIA às 12h, inclusive nos dias de longo (decisão do Leandro em 16/12/2026).** Nenhum dia pode ficar sem Short. Em toda execução, liste os vídeos agendados e confira se cada dia da janela tem um Short às 12h; se faltar, produza e agende primeiro o do dia mais próximo. (Em 16/12 os dias 17, 18 e 30/12 ficaram cobertos.)
- Reel: 21h, ou 12h no dia seguinte ao longo que ele divulga.
- Antes de agendar, liste os vídeos agendados do canal para não repetir dia, horário ou tema.

## Regras
- **Todo vídeo (longo, Short e Reel) leva música ou som de fundo (decisão do Leandro em 16/12/2026).** Longos: trilha original do `music_bed.py` (o `assemble.py` já inclui). Shorts/Reels do Canva: pedir trilha instrumental original no `audio.music` e conferir com `ffmpeg volumedetect` que o áudio não está mudo. Nunca publicar vídeo só com a voz.
- Nada de imagens, músicas ou personagens com direitos autorais. A trilha é a original do `music_bed.py`.
- Não usar o servidor AWS do Leandro nem os repositórios de outros projetos dele.
- Descrição: resumo, referências, nota de interpretação quando houver, CTA, "Imagens geradas com IA. Trilha original." e hashtags.
- Atualize o `historico.md` com cada vídeo agendado (tema, tipo, data, id).

## Instagram e Facebook (decisão do Leandro em 14/12/2026)
- Contas: Instagram @feemfatos.br (conta profissional, Criador de conteúdo) e Página do Facebook facebook.com/feemfatos.br, ligadas entre si. TikTok fica para depois.
- NÃO usar Zapier para isso (o Leandro quer evitar o limite). Publicar direto pelo Meta Business Suite (business.facebook.com → Criar reel, "Postar em: Fé em Fatos e feemfatos.br"), no navegador do app, agendando para o mesmo dia/horário do Short no YouTube.
- O Facebook bloqueia buscar arquivos de fora pela página: o vídeo precisa estar numa pasta do computador do Leandro e ser escolhido na janela de envio. Sem esse acesso, anotar em "Pendentes de redes" no historico.md.
- Objetivo: (1) os mesmos Shorts/Reels do YouTube, sempre chamando para o vídeo completo no YouTube (legenda: gancho + "Vídeo completo no YouTube: Fé em Fatos (link na bio)" + 3 a 5 hashtags do nicho); (2) posts próprios para engajamento, sempre no nicho bíblico: quiz "Verdadeiro ou falso?", "Quem foi?" (adivinhe o personagem), "Complete o versículo", carrossel de curiosidades, enquete nos stories, pergunta no fim de cada Reel.
- Nunca convidar os amigos do Facebook pessoal para curtir a Página (público fora do nicho derruba o alcance).
- Visual profissional: foto = a do canal; capa do Facebook = social/capa_facebook.jpg (1640x624, mesma arte da abertura).
- Testes de 14/12/2026:
  - Capa colocada pelo Chrome (extensão Claude in Chrome): Página no modo "Fé em Fatos" (Trocar agora), file_upload no input "Adicionar foto da capa" com o arquivo em /mnt/user-data/outputs/ (caminho do sandbox; caminho C:\ é recusado). Funcionou.
  - Reel pelo Chrome (Painel do criador → Planner → Criar um post → Reel → file_upload, até 10 MB): o arquivo entra e a legenda/rótulo de IA funcionam, mas o envio do vídeo trava em "Carregando 100%"/"Programando" (só OPTIONS para rupload.facebook.com, nenhum POST). Não resolvido.
  - Ao escolher "Programar" no Facebook, "Compartilhar no Instagram" fica desativado: agendamento só no FB. Para o Instagram agendado, só o Meta Business Suite (no Chrome ele abre com outro login, da Fast Leituras, sem acesso à Fé em Fatos; no navegador do app funciona, mas não aceita arquivo).
- MÉTODO QUE FUNCIONA (14/12/2026, Chrome com a extensão Claude in Chrome, logado na conta principal do Leandro):
  1. Abrir https://business.facebook.com/latest/reels_composer/?asset_id=1510001142197214&business_id=1180455204679851 ("Postar em: Fé em Fatos e feemfatos.br").
  2. O botão "Adicionar vídeo" cria um input de arquivo solto; antes de clicar, rodar no console da página um patch em HTMLInputElement.prototype.click que, para type=file, anexa o input ao body com aria-label "fef-video-input" e não abre a janela. Clicar em "Adicionar vídeo", achar o input com find e usar file_upload com o arquivo em /mnt/user-data/outputs/ (máx. 10 MB; recomprimir com ffmpeg para ~8 MB se precisar).
  3. Legenda no campo Texto (gancho + versículo + "▶ Vídeo completo no YouTube: Fé em Fatos (link na bio)" + pergunta + "🎨 Imagens criadas com IA." + 5 hashtags). Avançar → esperar a checagem de direitos autorais → Avançar → Programar → data e hora separadas para Facebook e Instagram (clicar na hora e digitar 12, nos minutos e digitar 00) → Programar. Aparece "Reel programado ... no Facebook e ... no Instagram".
  4. Conferir no Planner (business.facebook.com/latest/content_calendar).
- Reels agendados em 14/12/2026 (FB + IG, 12h): 16/12 Mulher de Ló; 21/12 Azazel; 24/12 Reis magos (curto); 25/12 Mirra; 26/12 Sodoma; 27/12 Reis magos (médio, 46 s, não está no YouTube).

## ETAPA OBRIGATÓRIA EM TODA EXECUÇÃO: Instagram e Facebook (decisão do Leandro em 14/12/2026)
Fazer depois do upload no YouTube, pelo Meta Business Suite no Chrome (método descrito acima), sempre postando em "Fé em Fatos e feemfatos.br" ao mesmo tempo. Cobrir a mesma janela de datas do YouTube.
- **Reels: 1 por dia às 12h**, o mesmo Short das 12h do YouTube, no mesmo dia e horário. Se houver Short das 20h no YouTube, ele vira o 2º Reel do dia, às 20h. Nunca mais de 2 Reels por dia.
- **Stories: 2 a 4 por dia**, agendados no Business Suite ("Criar story"). Mistura de: repost do Reel do dia; enquete "Verdadeiro ou falso?" sobre um fato bíblico; "Quem foi?" (dica de personagem, resposta no story seguinte); versículo do dia com o tema do vídeo da semana. Imagens 1080x1920 com o visual do canal (fundo escuro, dourado/branco, fonte do título).
- **Carrossel ou post de imagem: 2 a 3 por semana** (ex.: terça, quinta, sábado às 19h), sempre no nicho: "5 curiosidades sobre…", "Complete o versículo", "Mito ou verdade?", resumo em 5 a 7 lâminas de um vídeo longo da semana, terminando com pergunta e "Vídeo completo no YouTube (link na bio)". Lâminas 1080x1350.
- Toda legenda: gancho + referência bíblica + chamada para o YouTube (link na bio) + pergunta + "🎨 Imagens criadas com IA." quando houver imagem de IA + 3 a 5 hashtags do nicho. Indicar quando algo é tradição, e não Bíblia.
- Conferir no Planner (business.facebook.com/latest/content_calendar) e registrar no historico.md, seção "Redes". Se o Chrome não estiver disponível, anotar em "Pendentes de redes" e avisar o Leandro.

## Narração da série dos soldados (decisão do Leandro em 18/12/2026)
- O texto do Short (spec.json) tem que ser o texto inteiro narrado: no status do ElevenLabs, `generations[].prompt` vem cortado em 200 caracteres; use `media[].prompt` ou o texto original.
- Narração pelo ElevenLabs (conta do Leandro), voz Nassif (`acdKA5HckGxoxxvy40dA`), modelo `eleven_v4`, `generations_count` 1. Antes de um lote, conferir os créditos (`account_get_usage`) e estimar (`estimate_only`). Baixar pelo `download_url` (elevenlabsusercontent.com) e salvar como `narracao_nassif.mp3` na pasta do vídeo.

