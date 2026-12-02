# GitHub Pages deployment

GitHub Actions deploys the static site in `index.html`. On a phone, open the GitHub Pages URL in the browser and use **Add to Home Screen / Install app**. This installs the website as a Progressive Web App (PWA); it does not install or run the Windows `.exe`. The PWA shell is cached for offline viewing after the first successful visit.

## Enable deployment

In the repository, open **Settings → Pages → Build and deployment → Source**, select **GitHub Actions**, and save. Then open **Actions → Deploy website to GitHub Pages** and rerun the latest failed run, or push a change to `main`. The address is shown under **Settings → Pages → Visit site** after a successful deployment.
