# Vídeo indoor — painel de chamadas da Clínica Esmeralda

Endereço fixo no CNN: https://clinicaesmeralda.com/tv/painel.mp4

## Rotina
1. Receber os conteúdos do Élinton.
2. Ajustar as cenas em `gerar.py` (`python3 gerar.py preview` gera `previa.png`; `python3 gerar.py` gera `site/painel.mp4`; requer Pillow e ffmpeg).
3. Mostrar o vídeo e esperar a aprovação.
4. Só depois de aprovado, enviar para `main`: o GitHub Actions publica no site.

## Regras
- Vídeo mudo, 1920x1080, .mp4, marca turquesa/Montserrat.
- Saúde: sem promessa de resultado; profissional sempre com registro; dicas validadas pela responsável técnica.
- Nenhum dado de paciente. Senhas apenas nos Secrets do GitHub.
- O usuário FTP deve enxergar só `public_html/tv`. Nunca enviar arquivos para a raiz do site (o `.htaccess` de lá é do WordPress).
