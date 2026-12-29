# Cinema Noir para Jellyfin

Tema escuro para o Jellyfin, baseado no [NeutralFin](https://github.com/KartoffelChipss/NeutralFin), com fundo quase preto, painéis sólidos e ícones [Lucide](https://lucide.dev).

O que muda em relação ao NeutralFin:

- fundo quase preto no lugar do cinza;
- bibliotecas com fundo liso, sem a cor da arte vazando por trás;
- botão de play dos cartões só com o ícone branco no centro, no lugar do círculo verde;
- selo de assistido e contador de episódios em verde mais fechado, com contorno claro;
- barra de progresso na base do cartão, legível em capas claras e escuras;
- menus e janelas sólidos, sem efeito de vidro;
- fontes e ícones embutidos: o tema não acessa a internet.

Testado no Jellyfin 10.11.11 pelo Chromium, em tamanho de desktop e de celular. Ainda não testado dentro do Jellyfin Desktop nem no Jellyfin 12.

## Prévias

As artes são de teste, geradas para as capturas.

**Tela inicial**, com o plugin Media Bar

![Tela inicial](assets/inicio.webp)

**Biblioteca**

![Biblioteca de filmes](assets/filmes.webp)

**Séries**, com o contador de episódios não vistos

![Biblioteca de séries](assets/series.webp)

**Página do filme**

![Página do filme](assets/detalhes.webp)

**Botão de play e barra de progresso**, com o mouse sobre os cartões da esquerda

![Botão de play nos cartões](assets/botao-play.webp)

## Instalar

1. Abra o Jellyfin no navegador e entre como administrador.
2. Vá em **Painel de controle → Geral** (em algumas versões, **Branding**) e ache **CSS personalizado**.
3. Se já houver CSS no campo, guarde uma cópia e apague tudo.
4. Copie todo o conteúdo de `theme/CinemaNoir.css`, cole no campo e salve.
5. Feche e abra o Jellyfin Desktop.

O arquivo tem cerca de 200 KB porque leva as fontes dentro. É normal o campo demorar um instante ao colar.

Isso vale para todos que usam o servidor pela interface web. Para aplicar só na sua conta, cole em **Configurações → Exibição → CSS personalizado**.

### Arte de fundo

Ative **Configurações → Exibição → Imagens de fundo** (*Backdrops*) em cada dispositivo.

### Banner grande na tela inicial

O destaque rotativo da home não vem do tema: é o plugin [Media Bar](https://github.com/IAmParadox27/jellyfin-plugin-media-bar), instalado à parte no servidor. Testado com o Media Bar 2.4.13.0 e o File Transformation 3.0.0.0.

1. Em **Painel de controle → Plugins → Repositórios**, adicione `https://www.iamparadox.dev/jellyfin/plugins/manifest.json`.
2. No catálogo, instale **File Transformation** (obrigatório) e **Media Bar**.
3. Reinicie o Jellyfin e recarregue a página com `Ctrl+F5`.

Cada versão do plugin serve para uma versão exata do Jellyfin. Diferente do tema, ele acessa a internet: YouTube, se os trailers estiverem ligados (opção **Enable Trailers**), e fontes do Google.

## Atualizar

Repita a instalação, trocando todo o conteúdo do campo pelo arquivo novo.

## Remover

Apague o conteúdo do campo de CSS personalizado, salve e reabra o Jellyfin.

## Personalizar

Edite `src/cinema-noir.css` (as cores ficam no início) e gere o tema de novo. Precisa do [uv](https://docs.astral.sh/uv/):

```bash
uv run build.py
```

Não edite `theme/CinemaNoir.css`: ele é recriado a cada geração.

## Estrutura

```text
├── theme/CinemaNoir.css    arquivo para colar no Jellyfin
├── src/cinema-noir.css     ajustes deste tema
├── assets/                 prévias do README
├── vendor/                 NeutralFin, ícones, fontes e licenças originais
└── build.py                junta tudo em um arquivo
```

## Licença e créditos

GPL-2.0, a mesma do NeutralFin. Veja `LICENSE`.

- [NeutralFin](https://github.com/KartoffelChipss/NeutralFin) 1.4.0, de KartoffelChipss (GPL-2.0)
- [ElegantFin](https://github.com/lscambo13/ElegantFin), de lscambo13 (GPL-2.0), base do NeutralFin
- [Jellyfin-Lucide](https://github.com/KartoffelChipss/Jellyfin-Lucide) e Lucide (ISC)
- [Inter](https://github.com/rsms/inter) (OFL-1.1)
