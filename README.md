# .github

The profile and the default files of the organisation [LaertesAI](https://github.com/LaertesAI).

| Path | What GitHub does with it |
|---|---|
| [`profile/README.md`](profile/README.md) | shows it on the page of the organisation |
| [`profile/weave.png`](profile/weave.png) | the picture at the top, drawn by [`profile/weave.py`](profile/weave.py) |
| [`profile/lockups/`](profile/lockups) | ten lockups (picture, name and job) with 688 pixels, eight of them stand in the profile |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | links it when someone opens an issue or a pull request |
| [`SECURITY.md`](SECURITY.md) | shows it under Security of a repository |
| [`SUPPORT.md`](SUPPORT.md) | links it on the page for a new issue |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | links it in the community profile |
| [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE) | offers the forms "Bug report" and "Idea" |
| [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) | fills the text of a new pull request |

A default file counts for a public repository that has no file of the same kind. A repository with any file in its
own `.github/ISSUE_TEMPLATE` folder uses none of the forms here.

## With every release of Penelope

1. Draw the picture again. It needs Python with Pillow and a full clone of Penelope:

   ```sh
   python3 profile/weave.py ../Penelope
   ```

   The script prints the count of files and commits and the two dates. They belong into the line under the picture.
2. Change the version in `profile/README.md`.
3. Compare the table of measurements with `docs/RESEARCH.md` of Penelope. A newer run replaces the older one.
