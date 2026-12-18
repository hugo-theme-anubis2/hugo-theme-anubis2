# Anubis2 configuration reference

Theme options belong under `[params.anubis2]` in `hugo.toml` (or the equivalent YAML/JSON namespace). Hugo normalizes keys in `params`: `colorTheme` and `colortheme`, for example, refer to the same option. These docs and the example configurations use lowercase theme keys for consistency. CamelCase does not require a case-only migration.

The defaults below come from [params-helper.html](layouts/_partials/params-helper.html). The minimal example explicitly chooses `colortheme = "auto"`; the theme's fallback when the setting is omitted is `"light"`.

## Theme options

| Key | Default | Meaning |
| --- | --- | --- |
| `colortheme` | `"light"` | `"auto"`, `"light"`, or `"dark"`; auto follows the system until the reader chooses a mode. |
| `enablecolorthemeswitcher` | `true` | Show the manual color-mode button. |
| `enablecopycodebutton` | `true` | Show the copy button for highlighted code. |
| `enablesummary` | `true` | Show article summaries in post lists. |
| `enablereadmorebutton` | `false` | Show a read-more link for truncated summaries. |
| `enablerssicon` | `true` | Show the RSS icon when the home page has an RSS output. |
| `hidefooterattribution` | `false` | Hide the Hugo/theme attribution. |
| `readnextposts` | `0` | Number of related posts to show; `0` disables the section. |
| `tocwordcount` | `200` | Show a nonempty table of contents at or above this word count; `0` disables automatic display. |
| `enableheadinganchors` | `true` | Show the `#` self-link before Markdown headings. With `false` the headings keep their `id`, so the table of contents and `#section` links still work. |
| `logo` | none | Image path relative to `assets/`, shown instead of the text site title; see [Site logo](#site-logo). |
| `fediversecreator` | none | Mastodon handle such as `"@you@mastodon.social"` for `<meta name="fediverse:creator">` (author attribution on Mastodon link previews). A missing leading `@` is added. Pages can override it with `fediverseCreator` in front matter. |
| `openinnewtab` | `true` | Open external Markdown links (a different host) in a new tab; same-site links and anchors stay in the current tab. Does not affect site navigation. |
| `enablemathglobally` | `false` | Load MathJax globally instead of opting in per page. |
| `socialicons` | `[]` | Social links using `{ id, url }`; see below. |
| `customcss` | `[]` | CSS/Sass paths relative to `assets/`, or remote stylesheet URLs. Loaded after theme styles. |
| `customjs` | `[]` | JavaScript paths relative to `assets/` (minified and fingerprinted), or remote script URLs. Each script is loaded once with `defer`; files are not processed as Hugo templates. |
| `csstranspiler` | `"dartsass"` | Custom Sass compiler: `"dartsass"` (default) or `"libsass"` (only Hugo extended < v0.170.0). Any other value is a build error. Plain CSS does not invoke a compiler. |
| `police` | `false` | Optional Chinese public-security registration text, shown in the footer of Chinese (`zh*`) pages only. The first number in the text becomes the registration-lookup link; text without a number is not shown. |
| `icp` | `false` | Optional Chinese ICP registration text, shown in the footer of Chinese (`zh*`) pages only. |
| `services` | none | Comment and analytics service tables; see below. |

Sass/SCSS in `customcss` is compiled with [Dart Sass](https://gohugo.io/functions/css/sass/#dart-sass) by default; install it on the build host. LibSass was removed in Hugo v0.170.0, so `libsass` only works on older Hugo extended builds. If a `.scss`/`.sass` file cannot be compiled, the build stops with an explanatory error. No Sass installation is needed for built-in or custom plain CSS.

## Site parameters

The theme also reads these standard keys directly under `[params]` (not `[params.anubis2]`). They can be set per language in `[languages.<lang>.params]`.

| Key | Default | Meaning |
| --- | --- | --- |
| `author` | none | A name string, or a table with `name` and optional `email`. The name appears in the footer, the `author` meta tag, and JSON-LD. The email is used only for the RSS `managingEditor`, `webMaster`, and item `author`, which RSS 2.0 requires to be an email address. |
| `description` | none | Description for the home page and list pages without their own `description` (meta, Open Graph, Twitter), and for the home RSS feed. |
| `copyright` | `"© <author name>, <year>"` | `<meta name="copyright">`; also the RSS `<copyright>`, which is omitted when this is unset. The footer always shows `© <author name>, <year>`. |
| `dateFormat` | `"2006-01-02"` | [Go date layout](https://gohugo.io/functions/time/format/) for displayed post dates. Machine-readable dates and the `ideas` layouts always use `2006-01-02`. |
| `homeTitleSuffix` | none | Appended to the home page `<title>` as `Site title - suffix`. |
| `feedTitle` | site title | RSS channel title, used by every feed (home, section, and taxonomy). |
| `images` | none | Fallback Open Graph / Twitter image for pages without their own `images` or `cover`. An absolute URL, or a path relative to the site root. |
| `mainSections` | Hugo's default: the section with the most pages | Sections listed on the home page and in the home RSS feed. Their pages are marked up as articles (Open Graph `article`, JSON-LD `BlogPosting`), and the 404 page links to the first one. |
| `sectionsWithFullContentOnListPage` | `[]` | Section names whose list pages show full post content, paginated. Other section list pages show every post's title and metadata on one page. |
| `locale` | the language's `locale` | Overrides the `<html lang>` attribute. |

A `[[menu.footer]]` menu, using the same entry syntax as `[[menu.main]]`, adds links to the footer. Menu `url` values are resolved against the current language and the `baseURL` path; `pageRef` entries link to that page.

The theme links `/favicon.ico`, and links `/apple-touch-icon.png` only when your site has `static/apple-touch-icon.png`.

## Social icons

Use an icon `id` and an explicit URL:

```toml
[params.anubis2]
socialicons = [
  { id = "github", url = "https://github.com/your-name" },
  { id = "email", url = "mailto:you@example.org" }
]
```

Known IDs are listed in [data/social.yaml](data/social.yaml). Known providers also accept `{ id, name }`, where `name` is substituted into the provider's URL template; explicit URLs are preferable. Providers without a URL template in data/social.yaml (for example `gitlab`, `medium`, `notion`) and custom IDs must use `{ id, url }`; `{ id, name }` for them stops the build with an explanatory error. Custom IDs use SVG files in your site at `static/tabler-icons/<id>.svg` (not `fa-icons/`); the SVG is inlined, so use `stroke="currentColor"` or `fill="currentColor"` to follow the color mode. The `docs` icon is built into the icon renderer. Check [the icon renderer](layouts/_partials/features/font-awesome.html) when adding an icon.

## Site logo

```toml
[params.anubis2]
logo = "images/logo.svg"   # assets/images/logo.svg
```

An SVG logo is inlined into the page, so it can follow the color mode: use `fill="currentColor"` for parts that should match the site title, and `fill="var(--link-color)"` (or `class="logo-accent"`) for accents in the link color. Both switch with light and dark mode. Other image types (PNG, WebP, …) are shown with `<img>` and keep their own colors. The site title stays the logo's accessible name and link tooltip. The logo is `1.75rem` high; change it in custom CSS with `--site-logo-height`:

```css
:root { --site-logo-height: 2rem; }
```

If the file is not found under `assets/`, the build warns and the text title is shown.

## Extension hooks

To add markup without copying a theme template, create any of these files in your site. Each one is rendered with the current page as its context; a missing file renders nothing.

| File in your site | Where it is rendered |
| --- | --- |
| `layouts/_partials/extend/head.html` | At the end of `<head>` on every page (meta tags, analytics, styles). |
| `layouts/_partials/extend/footer.html` | In the footer, after the registration numbers and before the Hugo/theme attribution. |
| `layouts/_partials/extend/post-after.html` | On posts and pages, after the content and before "Read next" and comments. Not rendered on private pages. |
| `layouts/_partials/extend/home-before.html` | On the home page, after the `_index.md` content and before the post list. |
| `layouts/_partials/extend/home-after.html` | On the home page, after the post list and pagination. |

For example, a newsletter box after every post:

```go-html-template
{{/* layouts/_partials/extend/post-after.html */}}
{{ if eq .Section "posts" }}
<aside class="newsletter">Enjoyed “{{ .Title }}”? <a href="/subscribe/">Subscribe</a>.</aside>
{{ end }}
```

## Page options

These belong in a page's front matter, not in `[params.anubis2]`:

- `math: true` opts a page into MathJax.
- `toc: true` or `toc: false` overrides the automatic word-count threshold. A page still needs headings to produce a table of contents.
- `humanDeclared: true` displays the human-written declaration badge.
- `draft: true` requires `hugo server -D` for local preview and excludes the page from a normal production build.
- `description` is used for the meta description, Open Graph/Twitter cards, and JSON-LD. Without it, a regular page uses its summary (plain text, shortened to 160 characters).
- `images` (first entry) or `cover` sets the Open Graph / Twitter / JSON-LD / RSS image. A file name in the page bundle is used as a page resource; `/x.png` is relative to the site root, `x.png` to the page, and absolute URLs are used as is. The Open Graph / Twitter fallback is the site's `params.images`.
- `fediverseCreator` overrides the site's `fediversecreator` for that page.
- `favorite: true` adds a star after the title in lists and on the page.
- `disable_feed: true` leaves the page out of RSS feeds.
- `author` overrides the site author in the page's `author` meta tag; a string, a list, or a table with `name`. Email addresses are never printed.
- `authors` lists authors as `@name` in the post metadata. Each name links to its term page when an `authors` taxonomy is configured (`[taxonomies] author = "authors"`; list `categories` and `tags` too, because defining taxonomies replaces Hugo's defaults).
- `sitemap: { disable: true }` removes a page from the sitemap.
- `private: true` keeps the page out of the home page, section, taxonomy, and related-post lists, RSS feeds, and the sitemap, and marks it `noindex`. The page itself shows only a "private page" notice, not its content. List pages whose posts are all private are also `noindex` and left out of the sitemap. **Its bundle files (images, `icon.svg`) are still published by Hugo**; to stop that, add to the site configuration, for example for a `hidden` section:
  ```toml
  [[cascade]]
    [cascade.build]
      publishResources = false
    [cascade.target]
      path = "{/hidden,/hidden/**}"
  ```
  or put `build: { publishResources: false }` in each private page's front matter. (A theme cannot do this: Hugo ignores `cascade` in a theme's configuration, and a cascade target cannot match a front-matter value.)

A page bundle can include an `icon.svg` next to its `index.md`. It is shown before the title in lists and on the page in its own colors. In dark mode it sits on a small light plate so dark artwork stays visible; override `--post-icon-plate` in custom CSS to change or remove the plate.

MathJax recognizes `$…$` / `\(…\)` inline and `$$…$$` / `\[…\]` display math. So that Markdown does not alter TeX (for example `\,` or `_`), enable Goldmark's passthrough extension in the site configuration:

```toml
[markup.goldmark.extensions.passthrough]
enable = true
[markup.goldmark.extensions.passthrough.delimiters]
block = [['\[', '\]'], ['$$', '$$']]
inline = [['\(', '\)'], ['$', '$']]
```

The MathJax 4.0.0 bundle is served from your site; fonts and on-demand parts (speech/braille, extra TeX packages) load from jsDelivr.

Mermaid diagrams use fenced code blocks with the `mermaid` language; there is no theme parameter to enable them. Mermaid 13.0.0 is loaded from jsDelivr (pinned version), once per page, only on pages that contain a diagram.

If you override `layouts/baseof.html`, keep `{{ partial "features/page-scripts.html" . }}` before `</body>`: it loads MathJax and Mermaid for the page.

## Services

Adding a table under `params.anubis2.services.<name>` enables that service. Remove the whole table to disable it; an empty table still enables validation. Required fields are checked during rendering, including in development builds.

The built-in comment integrations are **Giscus, Disqus, and Utterances**. Configure the one you intend to use. Analytics integrations are **Google Analytics and Umami**.

### Giscus

```toml
[params.anubis2.services.giscus]
repo = "owner/repository"
repoid = "YOUR_REPOSITORY_ID"
category = "General"
categoryid = "YOUR_CATEGORY_ID"
datamapping = "pathname"
language = "en"
```

Obtain the repository/category values from [giscus.app](https://giscus.app/). `repo`, `repoid`, `category`, and `categoryid` are required. `datamapping` defaults to `"og:title"`. The widget language follows the page language (for example `zh-cn` → `zh-CN`, `pt-br` → `pt`); `language` (default `"en"`) is used only when the page language has no giscus translation. The widget follows the site's color mode, including the theme switcher.

`lazyload` defaults to `false`. When `true`, giscus loads only when the comments scroll into view (`data-loading="lazy"`).

### Disqus

```toml
[params.anubis2.services.disqus]
shortname = "YOUR_DISQUS_SHORTNAME"
```

`shortname` is required.

### Utterances

```toml
[params.anubis2.services.utterances]
repo = "owner/repository"
theme = "preferred-color-scheme"
issueterm = "pathname"
```

All three fields are required. `issueterm` accepts `pathname`, `url`, `title`, or `og:title`. An optional `label` is applied to the discussion issue. Supported themes are `github-light`, `github-dark`, `preferred-color-scheme`, `github-dark-orange`, `icy-dark`, `dark-blue`, `photon-dark`, `boxy-light`, and `gruvbox-dark`. With `theme = "preferred-color-scheme"` the widget follows the site's color mode, including the theme switcher (it uses `github-light` / `github-dark`). Any other theme is used as is.

### Google Analytics

```toml
[params.anubis2.services.googleanalytics]
gtag = "G-YOUR_MEASUREMENT_ID"
```

`gtag` is required.

### Umami

```toml
[params.anubis2.services.umami]
id = "YOUR_WEBSITE_ID"
url = "https://umami.example.org/script.js"
dnt = false
# shareurl = "https://umami.example.org/share/YOUR_SHARE_ID"
```

`id` and `url` are required. `dnt` defaults to `false`. (`datacache` is still accepted but ignored: Umami v2 dropped `data-cache`.) Optional `shareurl` adds a statistics link in the footer.

Analytics scripts are injected only when `hugo.IsProduction` is true. A normal `hugo` build uses production; `hugo server` uses development. Use `hugo --environment production` when explicitly checking the production output.

## Migrating older configurations

The important migration is the namespace and, for some options, the option name. Changing capitalization alone is unnecessary.

| Old setting under `params` | Current setting under `params.anubis2` |
| --- | --- |
| `colorTheme` | `colortheme` |
| `colorThemeSwitcher` | `enablecolorthemeswitcher` |
| `readMore` | `enablereadmorebutton` |
| `rssIcon` or `rssAsSocialIcon` | `enablerssicon` |
| `social` | `socialicons` using `{ id, url }` entries |
| `math` | `enablemathglobally` |
| `customCSS` / `customJS` | `customcss` / `customjs` |
| `disableSummary` | `enablesummary` with the boolean inverted |

Other theme settings such as `hidefooterattribution`, `readnextposts`, `police`, and `icp` also belong inside `params.anubis2`. For new options in v1.11.0 (`logo`, `enableheadinganchors`, `fediversecreator`, extension hooks), see the [v1.11.0 release notes](https://github.com/hugo-theme-anubis2/hugo-theme-anubis2/releases/tag/v1.11.0). For changes in v1.10.0 (Sass default, `customjs`, `openinnewtab`, post icons, section titles), see the [v1.10.0 release notes](https://github.com/hugo-theme-anubis2/hugo-theme-anubis2/releases/tag/v1.10.0). See the [full example](example-site/hugo.full.toml) when merging configuration changes; replace demo service accounts before publishing your own site.
