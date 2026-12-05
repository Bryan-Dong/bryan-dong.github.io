# Bingchen (Bryan) Dong — Academic Homepage

Source repository for [Bingchen (Bryan) Dong's academic homepage](https://bryan-dong.github.io/).

The static website is located in `site/`. Travel and cycling photographs are organized under `site/assets/photos/`, and the gallery index is rebuilt automatically by `scripts/build_gallery.py` during deployment.

The website is deployed through GitHub Actions using `.github/workflows/publish-pages.yml`, which publishes only the `site/` directory. Repository visibility is managed separately in GitHub repository settings.
