# MrTicTocTalk preview (noindex)

Browse: https://mrtictoctalk.com/mrtictoctalk-preview/

This repo only holds the workflow that builds a **noindex** preview of the `web/redesign` branch of
[williec677/williec677.github.io](https://github.com/williec677/williec677.github.io).
It reads that public repo and never writes to it. Production is unaffected.

* Checks every 10 minutes (GitHub schedules are best effort, so some checks are skipped by GitHub) and rebuilds when `web/redesign` changes, and once a day so dated posts appear.
* Rebuild now: Actions tab, "Build preview from web/redesign", Run workflow.
* Preview only changes, applied to the throwaway build copy: baseurl `/mrtictoctalk-preview`, meta robots
  `noindex, nofollow` on every page, no sitemap, no robots.txt, no IndexNow, no verification files,
  analytics and ads off, and `assets/social/` (about 1.1 GB of social media) left out.
* Do not commit website code here. Website work goes to `web/redesign` in the main repo.
