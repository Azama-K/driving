# 開発用の設定例。local_settings.py という名前でコピーして使う（local_settings.py は Git 管理対象外）
#   cp driving/local_settings.example.py driving/local_settings.py
#
# 新しい鍵は次のコマンドで作れる（過去に使った鍵は使い回さない）:
#   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
SECRET_KEY = 'ここに新しく作った鍵を貼る'

# 開発中だけ有効にする。本番の local_settings.py には書かない
DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# DEBUG=True のときは HTTPS を強制しない
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
SECURE_HSTS_SECONDS = 0
