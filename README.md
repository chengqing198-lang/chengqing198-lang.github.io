# Chenchen Wang · Quantitative research

Static portfolio and technical notes for [chengqing198-lang.github.io](https://chengqing198-lang.github.io/). The site has no build step. All styles, scripts, diagrams and math fonts are local.

## Publish

1. Place the files in the root of the GitHub repository `chengqing198-lang.github.io` under the account `chengqing198-lang`. Include the hidden `.nojekyll` file.
2. Push the site to `main`. In **Settings → Pages**, select **Deploy from a branch**, then **main** and **/(root)**. Save the configuration. See [GitHub Pages publishing sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
3. After publishing, open the homepage and a post directly. Check the two banner destinations independently. The [interactive workbench](https://chengqing198-lang.github.io/ecofin-risk-dmrv-workbench/) is served by a [separate repository](https://github.com/chengqing198-lang/ecofin-risk-dmrv-workbench).

## Preview and check

Open `index.html` directly or run `python -m http.server 8000 --bind 127.0.0.1` in this directory and visit [the local site](http://127.0.0.1:8000/). HTTP preview lets the pages share the saved language setting. The homepage and résumé have English and Chinese text. Each English article includes a Chinese abstract.

Run `python validate.py` with Python 3.9+ and Node.js 18+ on PATH. The offline checks cover UTF-8, HTML tag nesting, IDs, case-sensitive local links and fragments, CSS font references, SVG parsing, JavaScript syntax and KaTeX rendering. They do not test live websites.

To export a résumé, open `cv.html`, choose the language and select **Download / Print PDF**. Select A4 at 100% scale with browser headers and footers disabled.

## Research and maintenance

- `index.html` lists six preprints with concept and version DOIs for each paper and its software, plus the independent csaudit release. When updating a row, check the version DOI and corresponding GitHub tag together.
- `posts/` contains three standalone articles. Their figures are inline SVG. Each display equation is plain TeX inside a div with class `equation`.
- The 260.6× result concerns RMSE. Tail calculations depend on the assumptions stated in the carbon note. The water note uses illustrative costs for the W4/W5 dollar contrast. The credit examples are hypothetical.
- `assets/styles.css` includes responsive and print rules. `assets/site.js` handles language, printing and equations. The terrain illustration is schematic.

## License

Original site files use the [MIT license](LICENSE). [KaTeX 0.16.22](https://github.com/KaTeX/KaTeX/releases/tag/v0.16.22) retains its [upstream license](assets/katex/LICENSE). The local stylesheet references only WOFF2 fonts. Linked publications and software retain their own terms.
