<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/name-dark.svg">
    <img src="assets/name-light.svg" width="801" alt="Jayaprathap Nagaraj, drawn as GitHub contribution squares">
  </picture>
</p>

<p align="center">
  Java and Spring Boot developer. I build billing software for small workshops, and it runs in a real one.
</p>

<p align="center">Chennai, India</p>

<table>
  <tr>
    <td width="215" valign="top">
      <!-- Portrait slot: ships with the Yours Druggist Tamil channel mascot, not a photo.
           For a real photo, run: python3 tools/make_portrait.py your-photo.jpg
           It overwrites assets/portrait-light.svg and assets/portrait-dark.svg. Nothing else changes. -->
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/portrait-dark.svg">
        <img src="assets/portrait-light.svg" width="195" alt="The cartoon pharmacist mascot from the Yours Druggist Tamil channel, drawn in contribution squares">
      </picture>
    </td>
    <td valign="top">
      <p><strong>I build software for businesses that still run on paper, and I test it in a real shop.</strong></p>
      <ul>
        <li><strong>Now:</strong> Unite Tech, billing, job cards, inventory and profit for two-wheeler workshops. Live, used for real billing at a 35-year workshop, and in a 15-shop trial.</li>
        <li><strong>Before:</strong> B.Pharm, then data analytics.</li>
        <li><strong>Learning:</strong> Java and Spring Boot, daily since October.</li>
        <li><strong>Open to:</strong> junior Java / Spring Boot developer and QA roles.</li>
      </ul>
    </td>
  </tr>
</table>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg">
    <img src="assets/divider-light.svg" width="339" alt="">
  </picture>
</p>

## What I build

**Unite Tech** is billing, job cards, inventory, staff salary and profit analytics for two-wheeler workshops, in Tamil and English. Most shops in my area still write bills by hand, so the app has to be faster than a notebook: one screen to open a job, add parts and labour, take payment, and see what the month actually earned. It handles real billing at my father's workshop and is in trial with 15 mechanics.

<a href="https://unite-tech-jp.onrender.com"><strong>unite-tech-jp.onrender.com</strong></a> (free tier, first load can take 30 seconds)

`Java 21` `Spring Boot 4` `PostgreSQL 18` `REST APIs` `Vanilla JS` `Render` `Neon` `Cloudflare`

**Sri Lakshmi Auto Works** is a 3D site for that same 35-year workshop: the bike assembles part by part as you scroll, then rides through a city to the shop. Built with Three.js, English and Tamil.

<a href="https://sri-lakshmi-auto-works.surge.sh"><strong>sri-lakshmi-auto-works.surge.sh</strong></a>

`Three.js` `JavaScript` `GLB models`

**Jsu** is a voice-first personal assistant I use every day. It runs on Cloudflare Workers and Pages, with chat history kept encrypted on the device.

<a href="https://jsu-assistant.pages.dev"><strong>jsu-assistant.pages.dev</strong></a>

`Cloudflare Workers` `Cloudflare Pages`

**Yours Druggist Tamil** is a Tamil health and medicine channel where I explain drug myths and dosage as a pharmacist. 110 videos and counting, voiced by me.

<a href="https://www.youtube.com/@YoursDruggistTamil"><strong>youtube.com/@YoursDruggistTamil</strong></a>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg">
    <img src="assets/divider-light.svg" width="339" alt="">
  </picture>
</p>

## Stack

- **Languages:** Java, JavaScript, HTML, CSS, SQL, Python
- **Backend:** Spring Boot, REST APIs, PostgreSQL
- **Frontend:** vanilla JavaScript, responsive CSS, Three.js
- **Data:** pandas, NumPy, Power BI, Tableau
- **Tools:** Git, GitHub, VS Code, Eclipse, Postman, Render, Neon, Cloudflare

## How this page is built

The name and the dividers are hand-written SVG: GitHub contribution squares with a CSS animation inside the file. The portrait is the same grid, held still. No JavaScript, no badge or stats service, no tracking, nothing that can rate-limit or disappear. Light and dark ship as separate files, picked by `prefers-color-scheme`, so it reads properly on both themes. The scripts that generate them are in `tools/`.
