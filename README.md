# Anubis2 for Hugo

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) [![Netlify Status](https://api.netlify.com/api/v1/badges/750dfb45-73dc-4a96-8920-e701e0196959/deploy-status)](https://app.netlify.com/sites/hugo-theme-anubis2/deploys)

![Anubis2 on a laptop, a tablet and a phone, in light and dark modes](images/screenshot.png)

A minimal Hugo theme for personal blogs and technical writing, with readable code, multilingual pages, and light and dark modes.

[Live demo](https://hugo-theme-anubis2.netlify.app/) · [Features](Features.md) · [Parameters](PARAMS.md) · [Full example configuration](example-site/hugo.full.toml)

| Light | Dark |
| --- | --- |
| ![Home page in light mode](images/home-light.png) | ![Home page in dark mode](images/home-dark.png) |

## Features

- Light, dark, and system-following color modes, with a manual switcher.
- Multilingual pages, language switching, and RSS feeds.
- Collapsible table of contents, syntax highlighting, code copying, Mermaid diagrams, and opt-in MathJax.
- Phone layouts: navigation wraps onto more lines, and code blocks and wide tables scroll on their own.
- Giscus, Disqus, and Utterances comments; Google Analytics and Umami; Open Graph, Twitter card, and JSON-LD metadata.

## Screenshots

| Code | Math | Diagrams |
| --- | --- | --- |
| ![Code block with line numbers and highlighted lines in dark mode](images/code-dark.png) | ![MathJax inline and block formulas in light mode](images/math-light.png) | ![Mermaid diagrams in dark mode](images/diagram-dark.png) |

<p>
  <img src="images/mobile-home-light.png" width="260" alt="Home page on a 390-pixel phone viewport in light mode">
  &nbsp;
  <img src="images/mobile-article-dark.png" width="260" alt="Article with Mermaid diagrams on a 390-pixel phone viewport in dark mode">
</p>

## Who uses Anubis2

- [Social Futures Lab Blog](https://social.cs.washington.edu/sfl-blog/), University of Washington
- [Lucas M. Schnorr](https://www.inf.ufrgs.br/~schnorr/), UFRGS
- [DarkXero Bytes](https://bytes.xerolinux.xyz/), XeroLinux
- [Itsallcode Blog](https://blog.itsallcode.org/)
- [This is ZX81.org.uk](https://www.zx81.org.uk/)
- [Blog do Dunossauro](https://blog.dunossauro.com/)
- [Chris Malek - Tech Writings](https://chrismalek.me/)
- [Sam Searles-Bryant's blog](https://samueljsb.co.uk/blog/)
- [Krokante Krab](https://krokantekrab.be/)
- [Junyi's Lab](https://www.junyi.dev/), the maintainer's blog

Using Anubis2 on your site? Open a pull request to add it here.

## Quick start

Let a coding agent set it up for you, for example with [Claude Code](https://claude.com/claude-code):

```bash
claude "Help me install the Hugo theme https://github.com/hugo-theme-anubis2/hugo-theme-anubis2"
```

Or follow the steps below.

Install [Hugo](https://gohugo.io/installation/) **0.158.0 or later** (tested with 0.172.4) and Git. The standard Hugo edition is enough.

### Create a site and install the theme

```bash
hugo new site my-blog
cd my-blog
git init
git submodule add https://github.com/hugo-theme-anubis2/hugo-theme-anubis2.git themes/anubis2
```

For an existing Hugo site, run only the submodule command from the site root; initialize Git first if needed.

Alternatively, install the theme as a [Hugo Module](https://gohugo.io/hugo-modules/use-modules/) (requires Go). Initialize your site as a module, then import the theme instead of setting `theme = "anubis2"`:

```bash
hugo mod init github.com/your-name/my-blog
```

```toml
[module]
[[module.imports]]
path = "github.com/hugo-theme-anubis2/hugo-theme-anubis2"
```

With modules, the theme is not under `themes/anubis2`: copy an example configuration from the repository and remove its `theme` line.

For a new site, replace the generated `hugo.toml` with the [minimal example](example-site/hugo.minimal.toml):

```toml
baseURL = "https://example.org/"
locale = "en-us"
title = "My Blog"
theme = "anubis2"

[pagination]
pagerSize = 5

[params.author]
name = "Your Name"

[params.anubis2]
colortheme = "auto"

[markup.goldmark.renderer]
unsafe = true # Render raw HTML such as figures in Markdown.
```

Set `baseURL` to your deployed site's address and replace the title and author. When adapting an existing site, merge the relevant settings instead of replacing your configuration.

### Create a post and preview it

```bash
hugo new content posts/hello-world.md
hugo server -D
```

Add Markdown below the front matter in `content/posts/hello-world.md`, then open [localhost:1313](http://localhost:1313/). New posts are drafts (`-D` shows them). Set `draft = false` to publish, then run `hugo` to build into `public/`.

When cloning a site that already uses this theme, initialize its submodules before building:

```bash
git submodule update --init --recursive
```

## Common configuration

Theme settings belong under `params.anubis2`.

For navigation, add menu entries to `hugo.toml`. A menu item links to a page; it does not create that page.

```toml
[[menu.main]]
name = "Home"
url = "/"
weight = 1

[[menu.main]]
name = "Archive"
url = "/posts/"
weight = 2
```

Add social links to your existing `[params.anubis2]` table:

```toml
socialicons = [
  { id = "github", url = "https://github.com/your-name" },
  { id = "email", url = "mailto:you@example.org" }
]
```

See [PARAMS.md](PARAMS.md) for defaults, per-page options, and service configuration. The [full example](example-site/hugo.full.toml) also demonstrates language-specific menus. Its comments and analytics use demo accounts: replace those service tables with your own settings, or remove them.

## Custom styles

Create `assets/css/custom.css` in your site and add the following to your existing `[params.anubis2]` table:

```toml
customcss = ["css/custom.css"]
```

Paths are relative to `assets/`. Custom CSS loads after the theme styles, so you can override them without editing the theme submodule. For example, to remove the decorative article link icons:

```css
article.post .content a[href]::after {
  content: none !important;
}
```

For `.scss` or `.sass` files, install [Dart Sass](https://gohugo.io/functions/css/sass/#dart-sass) on your build host and list them in `customcss`. See [PARAMS.md](PARAMS.md#theme-options) for details.

## License

[MIT](LICENSE) © Junyi, 2020.
