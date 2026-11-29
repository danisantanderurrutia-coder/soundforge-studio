#!/bin/bash
set -e
ICONSET="/Users/danielsantander/Documents/caldero_freja/soundforge.iconset"
PNG="/Users/danielsantander/Documents/caldero_freja/soundforge_icon.png"
ICNS="/Users/danielsantander/Documents/caldero_freja/soundforge_icon.icns"

rm -rf "$ICONSET"
mkdir -p "$ICONSET"

sips -z 16 16     "$PNG" --out "$ICONSET/icon_16x16.png"
sips -z 32 32     "$PNG" --out "$ICONSET/icon_16x16@2x.png"
sips -z 32 32     "$PNG" --out "$ICONSET/icon_32x32.png"
sips -z 64 64     "$PNG" --out "$ICONSET/icon_32x32@2x.png"
sips -z 128 128   "$PNG" --out "$ICONSET/icon_128x128.png"
sips -z 256 256   "$PNG" --out "$ICONSET/icon_128x128@2x.png"
sips -z 256 256   "$PNG" --out "$ICONSET/icon_256x256.png"
sips -z 512 512   "$PNG" --out "$ICONSET/icon_256x256@2x.png"
sips -z 512 512   "$PNG" --out "$ICONSET/icon_512x512.png"
sips -z 1024 1024 "$PNG" --out "$ICONSET/icon_512x512@2x.png"

iconutil -c icns "$ICONSET" -o "$ICNS"
echo "Successfully generated $ICNS"
