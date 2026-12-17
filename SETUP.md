# Put this on your GitHub profile

Everything here is plain files. No build step, no hosting, no token needed.

```
README.md          the profile page
assets/            six SVG files: name, portrait and divider, light and dark
tools/             the two scripts that generate the SVGs (optional to keep)
```

---

## 1. Create the repo (browser, about 30 seconds)

1. Sign in as **Jayaprathap-Data-Science** and open `github.com/new`.
2. **Repository name:** `Jayaprathap-Data-Science`. It has to match your username exactly. That is the only thing that makes GitHub show a profile README.
3. **Description:** `Java + Spring Boot developer building billing software for small workshops`
4. Choose **Public**. Leave "Add a README file", .gitignore and license unticked.
5. Click **Create repository**.

The repo has to be public. GitHub only shows a profile README from a public repo named after your username. Your other repos (Unite-Tech, Assistant-for-Unite-Tech, J2-City, Jp-s-Cinematic-Portfolio) stay private and nothing here touches them. This repo holds only the README and the SVGs.

## 2. Upload the files

On the empty repo page:

1. Click the **uploading an existing file** link.
2. Drag in `README.md`.
3. Drag in the `assets` folder (all six SVG files).
4. Drag in the `tools` folder.
5. Click **Commit changes**.

With GitHub Desktop instead:

1. **File > Clone repository**, pick the new repo, clone it.
2. Copy `README.md`, `assets/` and `tools/` into the cloned folder.
3. Summary: `profile readme`. Click **Commit to main**, then **Push origin**.

## 3. Check it

Open `github.com/Jayaprathap-Data-Science`. The banner shows above the repo list, and the portrait and "What I build" sit under it.

If the banner is missing: check the repo is Public, check the name matches your username character for character, then hard refresh. GitHub caches the profile for a minute or two.

## 4. Fill the profile sidebar (optional, 1 minute)

Click **Edit profile** on your profile page:

- **Bio:** `Java + Spring Boot developer. Billing software for small workshops. Open to junior dev / QA roles.`
- **Website:** `https://unite-tech-jp.onrender.com`
- **Location:** `Chennai`

Then on the repo page, click the gear next to **About** and add topics: `java`, `spring-boot`, `postgresql`, `javascript`.

## 5. The portrait (already finished, optional to change)

The portrait ships as the cartoon pharmacist from your **Yours Druggist Tamil** channel, drawn in contribution squares. It is your own channel's mascot, not a photograph, and the README does not call it one. It is a finished panel, so the profile looks complete as it is.

**To use a real photo instead** (about one minute):

1. On your laptop: `pip install pillow`
2. Run: `python3 tools/make_portrait.py C:\path\to\your-photo.jpg --preview preview.png`
3. Open `preview-light.png` and `preview-dark.png` and look. Adjust if needed:
   - face too dark: `--gamma 0.8`
   - crop cuts the top of the head: `--top 0.1` (lower keeps more headroom; default 0.35)
   - want a bigger or smaller grid: `--cols 32 --rows 36` (default 28 x 32)
4. In the repo: **Add file > Upload files**, upload `assets/portrait-light.svg` and `assets/portrait-dark.svg` with the same names, commit. The README needs no change.

Good photo: head and shoulders, plain background, face filling the frame, even light. A photo grid is 28 x 32 squares, so big shapes survive and small detail does not.

**To rebuild the mascot panel** (same result as shipped):

```
python3 tools/make_portrait.py mascot.png --cols 48 --rows 56 --crop 0.30,0.05,0.70,0.52 \
  --key 016064 --key-tol 80 --posterize 0.34,0.72,0,4,1 --preview preview.png
```

`--key` is the background colour to drop, `--posterize T1,T2,L[,A,B]` sets the three luminance cut-offs and which square levels they map to. Flat cartoon art needs those fixed cut-offs rather than the photo mode's dithering.

## 6. Email on the profile (optional)

Under the `Chennai, India` line in `README.md`, add:

```html
<p align="center"><a href="mailto:jayaprathapnagaraj@gmail.com">jayaprathapnagaraj@gmail.com</a></p>
```

It is a public page, so that address will be scraped. Add it only if you want recruiter mail there.

## 7. Changing things later

- Name text: `python3 tools/make_name_svg.py --first JAYAPRATHAP --last NAGARAJ`, then upload `assets/name-light.svg` and `assets/name-dark.svg`.
- Colours: the `THEMES` block at the top of each script.
- The animation lives in CSS inside the SVG. Nothing to host, nothing to rebuild.

## Things to know

- The repo must stay **public**. Making it private removes the README from your profile.
- Do not rename the repo. A different name stops the profile README from showing.
- The Unite Tech demo is on Render's free tier, so the first load after a quiet spell can take around 30 seconds. The README says so, so nobody thinks the link is dead.
- The SVGs are self-contained: no JavaScript, no external fonts, no images, no tracking, no third-party counters.
