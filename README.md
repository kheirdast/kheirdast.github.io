# kheirdast.github.io

GitHub builds the site by itself. Save a file here and the page updates a minute or two later.

## Write a new post

**[Click here to start a post](https://github.com/kheirdast/kheirdast.github.io/new/main/_posts?filename=2026-01-31-short-title.md&value=---%0Atitle%3A%20%22My%20title%22%0A---%0A%0AFirst%20paragraph%2C%20also%20shown%20in%20the%20list%20of%20posts.%0A)**, then:

1. Change the date and the short title in the file name. Keep the pattern `YYYY-MM-DD-short-title.md`.
2. Change the title and write the text.
3. Press **Commit changes**.

The post appears on the Posts page.

- **Image:** upload it to `images/`, then write `![what it shows](/images/my-figure.png)`
- **Equations:** add the line `math: true` under the title, then write `$$ \tau = \mu \sigma_n $$`

## Change a page

Use **Edit this page** at the bottom of any page, or open the file directly:

| Page | File |
| --- | --- |
| Home | `index.html` |
| About, Contact, فارسی | `About.md`, `Contact.md`, `Persian.md` |
| Publications | `_data/publications.yml` |
| CV | `_data/cv.yml` (its publications come from `publications.yml`) |
| Codes | `Codes.md` |
| Courses | `_data/courses.yml`, with one folder per topic in `courses/` |
| Menu, links, job title | `_config.yml` |
| Visitor statistics | `goatcounter` in `_config.yml` |
| Colours | the first lines of `assets/style.css` |

In the `.md` pages, every line that starts with `##` opens a new box.

## Folders

- `courses/`: course PDFs. LaTeX sources are in each topic's `source/` folder and are not published on the site.
- `cv/`: the CV as a PDF. After changing `_data/cv.yml` or `_data/publications.yml`, rebuild it with `cv/source/make_cv.py`.
- `persian/`: Persian documents, organised the same way.
- `files/`: papers and older documents. `images/` and `media/`: figures and videos.
