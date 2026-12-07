# RGI7 alpha wiki (2021–2023)

> **These pages are outdated. The [RGI user guide](https://rgidata.org/user_guide)
> supersedes them**: it documents the released RGI 7.0, region by region. Use the
> user guide, not these pages, for anything about the RGI 7.0 dataset.

These pages are a copy of the former GitHub wiki of this repository. During the
preparation of RGI 7.0 (December 2021 to February 2023), the wiki documented the
"alpha" files: for each RGI region, which GLIMS submissions were selected, maps,
summary tables, known issues and links to the data and the executed notebooks.
It also explained how the community could review the alpha files.

The wiki was deleted on 2023-02-12, when its content went into the RGI user guide:
the pages were removed (commit message "Delete outdated") and the home page was
replaced by a single line, "This wiki has moved to
https://glims-rgi.github.io/rgi_user_guide" (the user guide is now at
<https://rgidata.org/user_guide>). The pages are kept here only as a record of the
alpha phase and of the review process.

## Source

- All pages except `Home.md`: wiki commit `5ce1c9fdd57890c07eb34dde4d9960ce15873eed`
  (2023-02-12), the last state before deletion.
- `Home.md`: wiki commit `1e1425e30f2a7884c3e8226170e44e08065dcd46` (2022-07-28), the
  last version of the home page with content (status of "RGI7 beta v0"). Its later
  versions only pointed to the user guide.
- The wiki history itself is still available with
  `git clone https://github.com/GLIMS-RGI/rgi7_scripts.wiki.git`.

The page content is unchanged, except for a three-line notice added at the top of
each page (archived, superseded by the user guide). The file names were simplified
(no brackets, commas or colons), for example `RGI03-(Arctic-Canada,-North).md` became
`RGI03-Arctic-Canada-North.md`.

## Links in these pages

- Images, data and executed notebooks are linked under
  `https://cluster.klima.uni-bremen.de/~fmaussion/misc/`. These links still work
  (December 2026). The numbers and maps are those of the alpha phase, not of the
  final RGI 7.0.
- Links between wiki pages (`https://github.com/GLIMS-RGI/rgi7_scripts/wiki/...`)
  no longer work: use the files in this folder instead.
- Trello cards were the queue of corrections to the GLIMS database; they may not be
  public.

## Pages

| File | Content |
| --- | --- |
| [Home.md](Home.md) | Status of RGI7 "beta v0" (July 2022): comparison with RGI6 per region, date statistics |
| [Contribute-to-the-review-process-of-RGI7-alpha.md](Contribute-to-the-review-process-of-RGI7-alpha.md) | Instructions for the community review of the alpha files |
| [RGI00-Region-files.md](RGI00-Region-files.md) | Changes to the RGI region and subregion files |
| [RGI00-Attributes.md](RGI00-Attributes.md) | Attributes implemented in RGI7 at the time (name, description, type, RGI6 equivalent) |
| `RGI01-Alaska.md` … `RGI19-Antarctic-and-Subantarctic.md` | One page per region: selected GLIMS submissions, maps, known issues, reviewers |
