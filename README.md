# alvaro-dev

Site institucional da **AL Software** (https://al-software.com), estático, em PT, EN e ES. Sem back-end e sem build no deploy.

## Rotas
| | PT | EN | ES |
|---|---|---|---|
| Home | `/` | `/en/` | `/es/` |
| Perfil do fundador | `/alvaro/` | `/en/alvaro/` | `/es/alvaro/` |

O switcher PT · EN · ES na barra leva para a mesma página no outro idioma e guarda a escolha
(quem escolheu EN/ES e abre uma URL em PT é levado ao seu idioma). Sem escolha salva, ninguém é redirecionado.

## Estrutura
- `src/i18n/{pt,en,es}.json`: **todos os textos**, metadados (título, descrição, keywords) incluídos.
- `src/home.html`, `src/alvaro.html`: templates. `{{chave.do.json}}` insere texto (`*_html` entra sem escape);
  `{{!bloco}}` insere listas renderizadas pelo `build.py`.
- `src/base.css`, `src/base.js`: estilo, tema e idioma compartilhados.
- `build.py`: gera os 6 HTMLs, com Open Graph, hreflang e JSON-LD por idioma, além de `sitemap.xml`, `robots.txt` e `site.webmanifest`.
- `assets/`: `og.png`, `og-en.png`, `og-es.png` (1200x630) e ícones; `favicon.ico` fica na raiz.

Os HTMLs gerados são commitados; o Netlify só serve os arquivos.

## Editar
```bash
# edite src/i18n/*.json (texto) ou src/* (layout), depois:
python3 build.py
```
Para adicionar um texto novo: crie a chave nos **três** JSONs e use `{{chave}}` no template.

## Testar local
```bash
python3 build.py && python3 -m http.server 8080
# http://localhost:8080/  /en/  /es/  /alvaro/  /en/alvaro/  /es/alvaro/
```
Use o servidor (não `file://`), porque os links são absolutos.

## Deploy (Netlify)
Import from Git, repo `alvaro-dev`. Build command: *(vazio)* · Publish directory: `.` (raiz). Cada push na `main` publica.
DNS na UOL Host: `A @ → 75.2.60.5` e `CNAME www → al-software.netlify.app`.
