#!/bin/sh
# Ambient Box: copy the app into dist/ and name the offline cache after what it holds,
# so a new build replaces the old one on the phone.   ./build.sh  ->  dist/ (serve it over HTTPS)
set -e
cd "$(dirname "$0")"
rm -rf dist && mkdir -p dist
cp src/index.html src/sw.js src/manifest.webmanifest src/icon-180.png src/icon-512.png dist/
HASH=$(cat dist/index.html dist/manifest.webmanifest dist/icon-*.png | shasum | cut -c1-10)
sed -i '' "s/__BUILD__/$HASH/" dist/sw.js
touch dist/.nojekyll
echo "dist: $(ls dist | tr '\n' ' ')(build $HASH)"
