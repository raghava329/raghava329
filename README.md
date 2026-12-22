# Portfolio site (static, for GitHub Pages)

## Put it live
1. In your GitHub account create a public repository named exactly raghava329.github.io (leave README and licence unticked).
2. On the empty repository page click "uploading an existing file", open this folder, select everything inside it (the folders assets, projects and tools, plus index.html, README.md and .nojekyll), drag it in, wait until the list finishes and click Commit changes. The site has 45 files, under the 100-file limit of the browser upload.
3. Settings, Pages: Source "Deploy from a branch", Branch main, Folder /(root), Save.
4. After one or two minutes the site is at https://raghava329.github.io (tick Enforce HTTPS).

## Edit later
- Text: edit index.html or projects/<name>.html, then commit. It is live in about a minute.
- Add a photo: copy it to assets/images/<project>/ and copy one <figure class="f"> block inside the grid of that project page, then change the file name and caption.
- Replace a photo: save the new file with the same name in the same folder.
- All text is also in tools/content.json. After editing it, run  python tools/build.py  to rebuild every page.
- Colours and fonts: the first lines of assets/css/style.css.
