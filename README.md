# Velocity

A responsive website about supercars and superbikes, built with plain HTML and CSS and deployed automatically with GitHub Actions.

**Live site:** https://lakshayagreat.github.io/Static-velocity-site/

![Velocity home page](docs/screenshot.jpg)

## How it is deployed

Every push to `main` starts the [workflow](.github/workflows/deploy.yml):

1. **Check:** a small Python script makes sure every image, file and section linked in the page exists.
2. **Deploy:** if the check passes, the site is published to GitHub Pages.

Pull requests run the check but do not deploy.

## Run it locally

```bash
git clone https://github.com/lakshayagreat/Static-velocity-site.git
cd Static-velocity-site
python -m http.server 8000
```

Open http://localhost:8000

To run the check: `python scripts/check_links.py`

## Hosting on Amazon S3

The site has no build step, so it also works on S3 static website hosting:

1. Create a bucket and turn on **Static website hosting** with `index.html` as the index document.
2. Upload `index.html`, `style.css` and the `images` folder.
3. Add a bucket policy that allows public `s3:GetObject` on the bucket's files.

## Notes

- The contact form is a demo and does not send messages.
- The photos belong to their owners and are used here only for practice.
