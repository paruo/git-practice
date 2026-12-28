# Git / GitHub 練習：割り勘計算

割り勘を計算するプログラムに「割引機能」を追加しながら、プルリクエストと GitHub Actions を体験します。
途中でわざとバグを入れて、Actions に見つけてもらいます。

| ファイル | 役割 |
|---|---|
| `warikan.py` | 割り勘を計算する本体 |
| `test_warikan.py` | 計算が正しいか確かめるテスト |
| `.github/workflows/test.yml` | テストを自動で実行する Actions の設定 |

必要なのは Git とテキストエディタだけです。テストは GitHub 上で動くので、PC に Python がなくても進められます。

📷 の場所でスクリーンショットを撮っておくと、まとめ資料にそのまま貼れます。

---

## 1. main に最初のコードを上げる

1. GitHub 右上の「+」→「New repository」で `git-practice` を作る。README などは追加せず、**空のまま**作成する
2. このフォルダをターミナルで開き、次を実行する（`ユーザー名` は自分のものに変える）

```
git init -b main
git add .
git status
git commit -m "割り勘計算を追加"
git remote add origin https://github.com/ユーザー名/git-practice.git
git push -u origin main
```

commit で名前とメールを聞かれたら、次を設定してからやり直す。

```
git config --global user.name "名前"
git config --global user.email "メールアドレス"
```

公開リポジトリではコミットのメールアドレスも公開されます。隠したい場合は、GitHub の Settings → Emails にある `noreply` のアドレスを使います。

3. GitHub の「Actions」タブを開き、緑のチェックが付くことを確認する 📷

## 2. ブランチを作り、バグ入りの機能を追加する

```
git switch -c feature/discount
```

`warikan.py` の `split_bill` の下、`if __name__` の上に追加する。

```python
def apply_discount(total, percent):
    """percent% 割引した後の金額を返す"""
    return total - percent
```

`test_warikan.py` の `if __name__` の上に追加する。

```python
class TestDiscount(unittest.TestCase):
    def test_10パーセント引き(self):
        self.assertEqual(warikan.apply_discount(1000, 10), 900)
```

変更を確認して push する。

```
git diff
git add .
git commit -m "割引機能を追加"
git push -u origin feature/discount
```

## 3. プルリクエストを作る（Actions が失敗する）

1. GitHub のリポジトリを開き「Compare & pull request」を押す
2. タイトルと説明（何を、なぜ変えたか）を書き「Create pull request」を押す
3. しばらく待つと、テストが **失敗（赤い×）** になる 📷
4. 失敗したチェックの詳細を開き、ログから `AssertionError: 990 != 900` を探す 📷

900円になるはずが990円になっています。10%ではなく10円引いているのが原因です。

## 4. 直して、もう一度 push する（Actions が成功する）

`warikan.py` の最後の行を直す。

```python
    return total * (100 - percent) // 100
```

```
git add .
git commit -m "割引の計算を修正"
git push
```

同じプルリクエストに修正が追加され、Actions が自動でもう一度動き、**成功（緑のチェック）** に変わる 📷

## 5. 差分を確認してマージする

1. 「Files changed」タブで変更内容を見直す 📷
2. 「Merge pull request」→「Confirm merge」を押す 📷
3. 「Delete branch」で使い終わったブランチを消す
4. 手元の main を最新にする

```
git switch main
git pull
git branch -d feature/discount
git log --oneline --graph
```

これで一周完了です。

---

## 余裕があれば

- **自分で機能を追加**：`split_bill` を100円単位で切り上げる関数を、同じ流れで追加する
- **コンフリクトを体験**：2つのブランチで同じ行を別々に変え、順番にマージする
- **Actions を変えてみる**：`test.yml` の `on:` に `workflow_dispatch:` を足し、main にマージすると、Actions タブから手動で実行できる

## 困ったとき

- **push で認証エラー**：GitHub のパスワードは使えない。Windows 版 Git ならブラウザのログイン画面で認証する。WSL などでは GitHub CLI を入れて `gh auth login` を実行する
- **`workflow` scope のエラーで push を拒否された**：認証に Actions の設定を変更する権限がない。GitHub CLI なら `gh auth refresh -s workflow` を実行する
- **Actions が動かない**：`.github/workflows/test.yml` が GitHub 上にあるか確認する。先頭が `.` のフォルダは表示されないことがある
