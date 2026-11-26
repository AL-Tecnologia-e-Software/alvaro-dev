# alvaro-dev

Landing page pessoal de Álvaro Leal — site estático de uma página, sem back-end.

- **`index.html`** — site pronto, auto-contido (deploy). Fontes via Google Fonts; sem build.
- **`_fragment.html`** — fonte editável; o `index.html` é gerado a partir dela.

## Deploy (Netlify)
Site estático, sem build.
- **Via Git**: Netlify → Add new site → Import from Git → repo `alvaro-dev`.
  Build command: *(vazio)* · Publish directory: `/` (raiz).
- **Drag & drop**: arraste `index.html` (ou a pasta) na tela do Netlify.

Domínio próprio: Netlify → Domain settings.

## Editar
Ajuste o conteúdo/estilo em `_fragment.html` e regenere o `index.html`:

```bash
python3 - <<'PY'
s=open('_fragment.html',encoding='utf-8').read()
i=s.index('</style>')+len('</style>'); head,body=s[:i],s[i:]
head='\n'.join(l for l in head.split('\n') if 'claude:viewport-fit-sides' not in l)
open('index.html','w',encoding='utf-8').write(
 '<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
 '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
 '<meta name="description" content="Álvaro Leal — Engenheiro de Software e desenvolvedor Front-end (React/TypeScript). Portfólio e contato.">\n'
 +head+'\n</head>\n<body>\n'+body.strip()+'\n</body>\n</html>\n')
PY
```
