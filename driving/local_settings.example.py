# このファイルを local_settings.py という名前でコピーして使う（local_settings.py は Git 管理対象外）
# 新しい鍵は次のコマンドで作れる:
#   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
SECRET_KEY = 'ここに新しく作った鍵を貼る'
