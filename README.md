# alvaro-dev

Site institucional da **AL Software**, estático, sem back-end e sem build no deploy.

## Rotas
- `/` → `index.html`: home da AL Software (quem somos, serviços, produtos, processo, contato).
- `/alvaro/` → `alvaro/index.html`: perfil do fundador (skills, experiência, formação).

## Estrutura
- `src/home.html`, `src/alvaro.html`: fonte editável de cada página.
- `src/base.css`, `src/base.js`: estilo, tema e contatos compartilhados.
- `build.py`: gera `index.html` e `alvaro/index.html` (auto-contidos) a partir de `src/`. Também é onde ficam
  título, descrição, Open Graph e JSON-LD de cada página, e ele gera `sitemap.xml`, `robots.txt` e `site.webmanifest`.
- `assets/`: `og.png` (1200x630) e ícones; `favicon.ico` fica na raiz.

Os HTMLs gerados são commitados; o Netlify só serve os arquivos.

## Editar
```bash
# edite src/*, depois:
python3 build.py
```

## Testar local
```bash
python3 build.py && python3 -m http.server 8080
# abra http://localhost:8080/ e http://localhost:8080/alvaro/
```
Use o servidor (não `file://`), porque os links são absolutos (`/`, `/alvaro/`).

## Deploy (Netlify)
- **Via Git**: Add new site → Import from Git → repo `alvaro-dev`.
  Build command: *(vazio)* · Publish directory: `/` (raiz).
- **Drag & drop**: arraste a pasta inteira (precisa levar `alvaro/`).

Domínio próprio: Netlify → Domain settings.
