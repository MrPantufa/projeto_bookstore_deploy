#!/usr/bin/env bash
set -e
cd ~
rm -rf ~/bookstore_pa
git clone https://github.com/MrPantufa/projeto_bookstore_deploy. ~/bookstore_pa
cd ~/bookstore_pa
python3.12 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
echo "OK. Agora volte na aba Web do PythonAnywhere e clique em Reload."
