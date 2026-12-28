<div align="center">

# 🏎️ Velocity
### Push code → GitHub Actions → Live site. ⚡

[![Deploy status](https://github.com/lakshayagreat/Static-velocity-site/actions/workflows/deploy.yml/badge.svg)](https://github.com/lakshayagreat/Static-velocity-site/actions/workflows/deploy.yml)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css&logoColor=white)
![Python](https://img.shields.io/badge/Link%20check-Python-3776AB?logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/Hosting-GitHub%20Pages-222222?logo=githubpages&logoColor=white)

**A responsive website about supercars and superbikes, checked and deployed automatically on every push.**

### [🌐 Open the live site](https://lakshayagreat.github.io/Static-velocity-site/)

[Demo](#-demo) • [Pipeline](#-how-a-push-goes-live) • [Quick Start](#-quick-start) • [Amazon S3](#-hosting-on-amazon-s3) • [Structure](#-project-structure)

</div>

---

## 🎯 What's This?

A static site built with plain HTML and CSS, with no framework and no build step. The interesting part is the pipeline: a broken image or link stops the deploy before visitors can see it.

| Layer | Tech |
|---|---|
| 🎨 Frontend | HTML, CSS (Grid and Flexbox) |
| 🔍 Link check | Python script |
| 🤖 CI/CD | GitHub Actions |
| 🌐 Hosting | GitHub Pages |

---

## 📸 Demo

![Home page](docs/01-home.jpg)

| Supercars | Gallery |
|---|---|
| ![Supercars section](docs/02-supercars.jpg) | ![Gallery section](docs/03-gallery.jpg) |

<details>
<summary><b>📱 See it on a phone</b></summary>

<img src="docs/04-mobile.jpg" alt="Phone view" width="300">

</details>

---

## 🔄 How a Push Goes Live

```mermaid
flowchart LR
    DEV([💻 git push]) --> CHECK[🔍 Check links and images]
    CHECK -->|all fine| DEPLOY[🚀 Deploy to GitHub Pages]
    CHECK -->|something is broken| STOP[🛑 Stop]
    DEPLOY --> LIVE([🌐 Live site])
```

<details>
<summary><b>👉 Step-by-step breakdown</b></summary>

1. **Push** code to `main`
2. **Check** that every image, file and page section linked in `index.html` exists
3. **Collect** only the files the site needs
4. **Deploy** them to GitHub Pages

Pull requests run the check but do not deploy. The deploy uses short-lived GitHub permissions, so there are no stored passwords or keys.

</details>

---

## ⚡ Quick Start

```bash
git clone https://github.com/lakshayagreat/Static-velocity-site.git
cd Static-velocity-site
python -m http.server 8000
```

Open http://localhost:8000 🎉

To run the link check yourself:

```bash
python scripts/check_links.py
```

---

## 📦 Hosting on Amazon S3

The same files also work on S3 static website hosting.

<details>
<summary><b>👉 Show the steps</b></summary>

1. Create a bucket and turn on **Static website hosting**, with `index.html` as the index document.
2. Upload `index.html`, `style.css` and the `images` folder.
3. Allow public access for the bucket and add this policy, with your own bucket name:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicRead",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::YOUR-BUCKET-NAME/*"
    }
  ]
}
```

</details>

---

## 📁 Project Structure

```text
Static-velocity-site/
├── index.html
├── style.css
├── images/
├── scripts/check_links.py     # finds broken links and images
├── .github/workflows/         # deploy.yml (CI/CD)
└── docs/                      # screenshots
```

---

## 🧠 What I Have Learnt

`HTML and CSS` · `Responsive design` · `GitHub Actions` · `GitHub Pages` · `CI checks` · `Git branching and merging` · `S3 static hosting`

> **Note:** The contact form is a demo and does not send messages. The photos belong to their owners and are used here only for practice.

---

<div align="center">

**Built by [Lakshaya Sharma](https://www.linkedin.com/in/lakshayasharma-devops/)**

</div>
