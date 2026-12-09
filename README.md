# Site da d.Farm

Publicado em https://dfarm-studio.github.io (GitHub Pages, publica sozinho a cada envio). Pasta: ~/Library/Application Support/Fazenda de Agentes/site-dfarm (fora de Documentos, onde o launchd não tem permissão).

- `gerar_site.py` gera `index.html` (PT), `en/index.html` (EN) e `amostras/index.html`. Edite os textos e serviços lá.
- `assets/style.css` é o visual.
- `amostras/<nome>/` são as amostras que o Prospector (agente 15) faz para cada empresa antes do e-mail.
  Elas ficam fora das listas e sem indexação; só quem recebe o link vê. Para mostrar uma amostra no site
  (com autorização do cliente), mude `"publica": false` para `true` em `amostras/amostras.json`.
- Quem publica: `amostras_dfarm.publicar()` na fazenda (token "d.Farm GitHub Site" no Acesso às Chaves).
