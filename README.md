# driving

Django 製の Web サイト。

- Python 3.12 以上（3.10 以上で動作）
- Django 5.2 LTS（サポートは 2028 年 4 月まで）

## 開発環境のセットアップ

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt

cp driving/local_settings.example.py driving/local_settings.py
# local_settings.py の SECRET_KEY に、次のコマンドで作った鍵を貼る
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

python manage.py migrate
python manage.py runserver
```

`driving/local_settings.py` は Git の管理対象外。鍵やパスワードはコミットしない。

## 本番の設定（環境変数）

| 変数 | 必須 | 内容 |
|---|---|---|
| `DJANGO_SECRET_KEY` | ○ | 50 文字以上のランダムな鍵。開発用とは別のものを使う |
| `DJANGO_ALLOWED_HOSTS` | ○ | 公開するドメイン（カンマ区切り）。`*` は使わない |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | ○ | `https://` 付きのドメイン（カンマ区切り） |
| `DJANGO_ADMIN_URL` | 推奨 | 管理画面の URL（例: `manage-8f3k2/`）。初期値は `admin/` |
| `DJANGO_BEHIND_PROXY` | | nginx などが HTTPS を終端するなら `True` |
| `DJANGO_SECURE_HSTS_SECONDS` | | 初期値 3600。問題がなければ 31536000 に延ばす |
| `DJANGO_DEBUG` | | 本番では設定しない（初期値は False） |

公開前に次を確認する。

```sh
python manage.py check --deploy   # 下の 2 件以外の警告が出ないこと
python manage.py collectstatic    # staticfiles/ を Web サーバーから配信する
```

`security.W005`（サブドメインにも HSTS）と `security.W021`（HSTS preload）は、一度有効にすると取り消しにくいため初期値では無効にしている。サブドメインもすべて HTTPS で運用すると決めたら、`DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS=True` にする。

- アプリケーションサーバーには gunicorn などを使い、`runserver` は使わない
- 本番のデータベースは PostgreSQL などを使い、SQLite のファイルを公開ディレクトリに置かない
- 管理画面には強いパスワードを使い、可能ならアクセス元 IP の制限や二段階認証を入れる
