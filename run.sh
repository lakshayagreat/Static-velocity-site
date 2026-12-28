# Replaces the files in this repo with the ones from <repo name>.zip, then pushes.
main() {
  set -e
  cd "$(git rev-parse --show-toplevel)"
  name=$(basename -s .git "$(git remote get-url origin)")
  if [ ! -f "$name.zip" ]; then
    echo "STOPPED: $name.zip not found. Nothing was changed."
    exit 1
  fi
  tmp=$(mktemp -d)
  cp "$name.zip" "$tmp/new.zip"
  unzip -tq "$tmp/new.zip"
  git rm -rqf .
  unzip -qo "$tmp/new.zip"
  rm -f run.sh "$name.zip"
  git add -A
  git commit -qm "Clean up project and improve README"
  git push
  echo "ALL DONE"
}
main
exit
