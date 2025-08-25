#!/usr/bin/env bash
set -e

APP_DIR="bookstore_pa"
REPO="$(git remote get-url origin 2>/dev/null || echo 'COLOQUE_AQUI_SUA_URL_GIT')"

cd ~
rm -rf "$APP_DIR"
git clone --depth 1 "$REPO" "$APP_DIR"
cd "$APP_DIR"

python3.10 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

python manage.py migrate
python manage.py collectstatic --noinput

echo
echo "OK! Volte na aba Web do PythonAnywhere e clique em RELOAD."
echo "URL: https://MrPantufa.pythonanywhere.com/"
