# Anubis2 features

See the [README](README.md) for installation and [PARAMS.md](PARAMS.md) for configuration and defaults.

## Reading and navigation

- Light, dark, and system-following color modes with a manual switcher.
- Multilingual pages and language switching.
- Collapsible table of contents, post summaries, related posts, and RSS.
- Mobile navigation stays on one line and scrolls horizontally when needed.
- Mobile article titles and language links occupy separate lines; metadata wraps naturally.
- Wide data tables and code blocks scroll within the reading column.
- Figure captions, smaller muted footnotes, and decorative article link icons.
- A print stylesheet for articles.

The mobile and article styling improvements were introduced in v1.9.0. The current release is **v1.11.0**. See the [release notes](https://github.com/hugo-theme-anubis2/hugo-theme-anubis2/releases/tag/v1.11.0) for upgrade guidance.

## Technical writing

- Syntax highlighting, line numbers, highlighted lines, and code copying.
- Mermaid fenced code blocks with light/dark theme handling.
- MathJax, enabled with page front matter `math: true` or the global `enablemathglobally` option.
- Styled inline code, keyboard shortcuts, blockquotes, and callout shortcodes.
- Optional human-written declaration badge via `humanDeclared: true`.
- In dark mode, transparent `.svg` images inside a post get a white backdrop so dark line art stays readable. Images with class `emoji`, `icon`, `icon-*`, or `*avatar*` are excluded.

## Shortcodes

Callouts take one quoted plain-text argument (Markdown is not rendered). The label (Note, Tip, Important, Warning, Caution) is shown in English:

```markdown
{{< note "Shown with a Note label." >}}
{{< tip "Shown with a Tip label." >}}
{{< important "Shown with an Important label." >}}
{{< warning "Shown with a Warning label." >}}
{{< caution "Shown with a Caution label." >}}
```

`icon` inlines one of the theme's [Tabler icons](layouts/_partials/tabler-icons/) at text size; the [social icons demo](example-site/content/posts/icons.md) shows them all. Add your own as `layouts/_partials/tabler-icons/<id>.svg` in your site.

```markdown
{{< icon "github" >}}
```

`video` embeds an HTML5 video with controls. `src` and `type` are required. Optional:

- `caption` (Markdown) and `title` put the video in a bordered figure with a caption, like images; the title is shown as a heading above the caption.
- `width`: a number of pixels (`480`) or any CSS width (`60%`, `20rem`). By default the video fills the content width.
- `class`: added to the figure, or to the `<video>` when there is no caption or title.
- `alt` sets the accessible label (default: the caption text, then the title).
- `preload` defaults to `metadata`.

```markdown
{{< video src="demo.mp4" type="video/mp4" title="Demo" caption="A short demo" width="60%" >}}
```

`step` and `ai-full` are used by the ideas section below.

## Ideas section

Pages in `content/ideas/` use dedicated layouts: a timeline of thinking steps on each page, and a list showing each idea's status, first tag, question, and takeaway. Create one from the theme's archetype:

```bash
hugo new content ideas/my-idea.md
```

The front matter adds `status` (free text, such as `raw`), `question`, and `key_takeaway`; the first entry in `tags` is shown as the primary tag. The body is a sequence of `step` shortcodes; `name` labels the step, an optional `ai` adds a one-line excerpt, and `ai-full` wraps a full AI response in a collapsed block:

```markdown
{{< step name="asked AI" ai="Short excerpt of the answer" >}}
What I asked and why.

{{< ai-full >}}
The full response, rendered as Markdown.
{{< /ai-full >}}
{{< /step >}}
```

The home page lists only `params.mainSections` (see [PARAMS.md](PARAMS.md#site-parameters)); add `ideas` there to include ideas.

## Integrations and customization

- Comments: Giscus, Disqus, and Utterances. Giscus, and Utterances with `preferred-color-scheme`, follow the site's color mode, including the theme switcher; Giscus also follows the page language.
- Analytics: Google Analytics and Umami, included only in production builds.
- Social icons, including custom SVG icons.
- Custom CSS, optional Sass/SCSS, and custom JavaScript.
- Extension hooks: add your own markup to `<head>`, the footer, after posts, and before or after the home page post list without copying theme templates; see [PARAMS.md](PARAMS.md#extension-hooks).
- A site logo (an inlined SVG can follow the light/dark color mode), an option to hide the `#` heading anchors, and Mastodon `fediverse:creator` attribution; see [PARAMS.md](PARAMS.md#theme-options).
- Canonical URLs, translated-page alternate links, Open Graph and Twitter card metadata, and structured data.
- Page options such as `private`, `favorite`, `disable_feed`, `cover`, and bundle `icon.svg`; see [PARAMS.md](PARAMS.md#page-options).

## Theme CSS variables

Custom CSS can override these variables:

- `--site-logo-height`: height of the `logo` image (default `1.75rem`).
- `--page-title-size`: page titles (default `1.625rem`, `1.5rem` on small screens) and `--mono-font`: the code font stack. Both are set on `:root`.
- Per color mode: `--hint-note-color`, `--hint-tip-color`, `--hint-important-color`, `--hint-warning-color`, `--hint-caution-color` (callout shortcodes), `--badge-border-color` (human-written badge), and `--img-plate-bg` / `--img-plate-padding` (the backdrop behind transparent SVG images in posts; white with padding in dark mode, none in light mode), and `--post-icon-plate` (the plate behind a post's `icon.svg`; light gray in dark mode, none in light mode).

The color-mode variables are set on `html[data-theme="light"]` and `html[data-theme="dark"]`, so use the same selectors to override them. For example, to turn off the SVG backdrop:

```css
html[data-theme="dark"] {
  --img-plate-bg: transparent;
  --img-plate-padding: 0;
}
```

## Example content

The [example site](example-site/content/posts/) includes Markdown, code, math, diagram, and summary-rendering examples. These are demonstration fixtures, not a claim of automated test coverage.
