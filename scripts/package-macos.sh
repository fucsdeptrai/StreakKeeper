#!/usr/bin/env bash
set -euo pipefail

signed=false
case "${1:-}" in
  --signed)
    : "${VPK_SIGN_APP_IDENTITY:?Set the Developer ID Application identity}"
    : "${VPK_SIGN_INSTALL_IDENTITY:?Set the Developer ID Installer identity}"
    : "${VPK_NOTARY_PROFILE:?Set the notarytool Keychain profile}"
    signed=true
    set -- --signAppIdentity "$VPK_SIGN_APP_IDENTITY" \
      --signInstallIdentity "$VPK_SIGN_INSTALL_IDENTITY" --notaryProfile "$VPK_NOTARY_PROFILE"
    if [[ -n "${VPK_KEYCHAIN:-}" ]]; then
      set -- "$@" --keychain "$VPK_KEYCHAIN"
    fi
    ;;
  '') set -- ;;
  *) echo "Usage: bash scripts/package-macos.sh [--signed]" >&2; exit 2 ;;
esac

version=$(uv run --locked --python 3.11 python -c "from importlib.metadata import version; print(version('streakkeeper'))")
./.vpk/vpk pack --packId StreakKeeper --packVersion "$version" \
  --packDir dist/StreakKeeper.app --runtime osx-arm64 --channel osx-arm64 --outputDir dist/releases \
  "$@"

if [[ "$signed" == true ]]; then
  installer=dist/releases/StreakKeeper-osx-arm64-Setup.pkg
  pkgutil --check-signature "$installer"
  xcrun stapler validate "$installer"
  extracted=$(mktemp -d)
  trap 'rm -rf -- "$extracted"' EXIT
  ditto -x -k dist/releases/StreakKeeper-osx-arm64-Portable.zip "$extracted"
  codesign --verify --strict --deep "$extracted/StreakKeeper.app"
  xcrun stapler validate "$extracted/StreakKeeper.app"
fi
