---
name: ffmpeg-pro
description: Escreve comandos de FFmpeg para converter, comprimir, cortar, legendar, extrair áudio e processar vídeos em lote. Use quando a pessoa quiser deixar um vídeo mais leve, trocar de formato, cortar um trecho sem perder qualidade ou automatizar uma pasta de arquivos.
category: media
---

# FFmpeg Pro

> Adaptação em português de "ffmpeg-pro" (crédito e licença em CREDITOS.txt).

## Visão geral

O FFmpeg é o canivete suíço da mídia: conversão, compressão, corte, legenda, transmissão, miniaturas e GIFs. Tudo por comando, tudo grátis. Profissionais usam para processar muitos arquivos de uma vez, o que nenhum programa de clique faz. Esta skill cobre os padrões essenciais: as opções que você realmente usa, o controle de qualidade e receitas para as 20 tarefas que resolvem 95% do trabalho de verdade.

Como aplicar: a pessoa descreve o que quer em português (arquivo, formato, onde vai usar). Você escreve o comando pronto para copiar, explica cada parte em poucas linhas e lembra de testar em uma cópia do arquivo. Troque os nomes de arquivo pelos dela.

## Quando usar

- Converter vídeo e áudio entre formatos e codecs
- Comprimir arquivos para a web ou para aplicativos de mensagem
- Cortar, juntar ou extrair trechos sem reconverter
- Queimar legendas no vídeo ou extrair faixas de legenda
- Processar arquivos em lote com scripts

## Conceitos principais

- **A estrutura básica.** `ffmpeg -i entrada.mp4 [opções] saida.mp4`. As opções antes do `-i` valem para a entrada e as depois, para a saída. A ordem importa: `-ss` antes do `-i` é busca rápida, depois do `-i` é busca precisa.
- **Codecs: `-c:v` e `-c:a`.** `copy` copia o fluxo sem reconverter (instantâneo e sem perda). `libx264` e `libx265` para vídeo, `aac` para áudio. A taxa padrão do aac é baixa: sempre defina `-b:a 192k` ou mais.
- **Controle de qualidade: CRF.** O Constant Rate Factor: `-crf 23` é o padrão do x264 (menor = melhor qualidade e arquivo maior). Pontos bons: 18 a 20 (alta qualidade), 21 a 24 (entrega na web), 28 ou mais (arquivo pequeno, perda visível). Um número só vence adivinhar a taxa de bits na maioria dos casos.
- **Presets trocam tempo por tamanho.** `-preset slow` comprime melhor que `ultrafast` no mesmo CRF: mesma qualidade, arquivo menor, conversão mais lenta. Para uma conversão avulsa, `medium` ou `slow` compensa. Para transmissão ao vivo, `ultrafast`.
- **Filtros: `-vf` e `-af`.** Cadeias de filtros de vídeo e áudio: `scale`, `crop`, `fps`, `subtitles`, `loudnorm`, `volume`. Encadeie com vírgula: `-vf "scale=1280:-1,subtitles=legenda.srt"`.
- **Nunca sobrescreva sem querer.** O FFmpeg pergunta antes de sobrescrever. Em scripts use `-n` (nunca sobrescrever) ou `-y` (sempre). Teste em cópias: uma opção errada pode destruir a única cópia.

## Fluxo prático

**Receitas essenciais (adapte os nomes de arquivo):**

1. **Comprimir para a web (H.264):**
   `ffmpeg -i entrada.mp4 -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 192k -movflags +faststart saida.mp4`
   (`faststart` põe os metadados no começo do arquivo, para tocar na web antes de baixar tudo.)
2. **Comprimir ainda menor (H.265):**
   `ffmpeg -i entrada.mp4 -c:v libx265 -crf 26 -preset medium -c:a aac -b:a 160k -tag:v hvc1 saida.mp4`
3. **Cortar sem reconverter:**
   `ffmpeg -ss 00:01:30 -i entrada.mp4 -t 00:00:45 -c copy trecho.mp4`
4. **Extrair o áudio:**
   `ffmpeg -i entrada.mp4 -vn -c:a libmp3lame -b:a 192k audio.mp3`
5. **Converter para GIF (boa qualidade, paleta em duas etapas):**
   `ffmpeg -i entrada.mp4 -vf "fps=15,scale=480:-1:flags=lanczos,palettegen" paleta.png`
   `ffmpeg -i entrada.mp4 -i paleta.png -lavfi "fps=15,scale=480:-1:flags=lanczos[x];[x][1:v]paletteuse" saida.gif`
6. **Queimar legenda no vídeo:**
   `ffmpeg -i entrada.mp4 -vf "subtitles=legenda.srt:force_style='FontSize=18'" -c:a copy saida.mp4`
7. **Tirar uma miniatura (um quadro):**
   `ffmpeg -ss 00:00:10 -i entrada.mp4 -frames:v 1 miniatura.jpg`
8. **Juntar arquivos com o mesmo codec:**
   - Escreva um arquivo de lista (`file 'a.mp4'` em cada linha) e rode:
   `ffmpeg -f concat -safe 0 -i lista.txt -c copy junto.mp4`
9. **Normalizar o volume (podcast em -16 LUFS):**
   `ffmpeg -i entrada.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 saida.wav`
10. **Converter uma pasta inteira em lote:**
    `for f in *.mov; do ffmpeg -i "$f" -c:v libx264 -crf 23 -c:a aac -b:a 192k "${f%.mov}.mp4"; done`

## Erros comuns

- **Esquecer a taxa do áudio (`-b:a`).** A taxa padrão do aac (cerca de 128k ou menos) pode piorar o som de forma audível. Sempre defina.
- **Reconverter quando `copy` resolvia.** Cortar ou trocar de container com as opções padrão reconverte sem necessidade: mais lento e com perda. Use `-c copy` quando não mudar os fluxos.
- **Confundir a posição do `-ss`.** Antes do `-i`: rápido, mas limitado aos quadros-chave (o corte "gruda" neles). Depois do `-i`: preciso no quadro, porém mais lento. Para cortes precisos, ponha depois.
- **Esquecer o `faststart` na web.** Sem `-movflags +faststart`, o MP4 precisa baixar inteiro antes de tocar. Sempre inclua para entrega na web.
- **Sobrescrever os originais.** Converter no próprio arquivo ou usar `-y` em um laço sobre a pasta de origem. Gere a saída em outra pasta, confira e só depois limpe.
- **Ignorar o formato de pixel.** Alguns players engasgam com `yuv444p` que o x264 pode gerar em certas entradas. Adicione `-pix_fmt yuv420p` para a máxima compatibilidade.
