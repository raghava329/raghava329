# Portfolio site (static, for GitHub Pages)

## Put it live
1. Make a GitHub account and turn on two-factor login (Settings, Password and authentication).
2. Create a new public repository named exactly `YOURUSERNAME.github.io` (your real username). Leave README and licence unticked.
3. On the empty repository page click "uploading an existing file", open this folder, select everything inside it, drag it in, wait until the list finishes, and click Commit changes. The site has 42 files, under the 100-file limit of the browser upload. For bigger updates later use GitHub Desktop (desktop.github.com).
4. Settings, Pages: Source "Deploy from a branch", Branch main, Folder /(root), Save.
5. After one or two minutes the site is at https://YOURUSERNAME.github.io (tick Enforce HTTPS).

## Edit later
- Text: edit index.html or projects/<name>.html, commit. Live in about a minute.
- Add a photo: copy it to assets/images/<project>/ and add a figure block inside the grid of that project page, for example
  <figure class="f"><div class="frame"><img src="../assets/images/tower/new.png" alt="Description" loading="lazy"></div><figcaption>Caption</figcaption></figure>
- Replace a photo: save the new file with the same name in the same folder.
- Optional: all text is in tools/content.json; run  python tools/build.py  to rebuild every page.
- Colours, fonts, spacing: assets/css/style.css.
