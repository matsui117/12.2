# 04 Reviewerの設定

[← 03 権限の設定](03-permissions.md) ｜ [目次に戻る](../README.md#補足資料の目次)

> **この章の目標**　Pull Request（PR）でレビューを依頼し、確認・修正を経て変更を `main` に取り込む。

## 4-1. Reviewerとは

**Reviewer（レビュー担当者）** は、PRの変更内容を確認し、コメントや承認を行う人です。**Reviewers** で指定するのは、そのPRの担当者です。リポジトリへのアクセス権は02・03章で設定します。

## 4-2. PRを作ってレビューを依頼する

1. 招待されたメンバーは **Code** メニューからURLを取得してcloneします。すでにclone済みなら、`git status` で作業中の変更がないことを確認し、`main` に切り替えて `git pull --ff-only` で更新します。
2. リポジトリのフォルダで `git switch -c docs/add-team-note` を実行し、`team-note.md` を作成します。「# チーム開発メモ」と、03章で決めたルールを1つ書きます。
3. 次のコマンドを1行ずつ実行します。

   ```bash
   git add team-note.md
   git diff --staged
   git commit -m "Add team development note"
   git push -u origin docs/add-team-note
   ```

4. GitHubで **Compare & pull request** を押します。表示されない場合は **Pull requests → New pull request** を選びます。取り込み先の **base** を `main`、変更元の **compare** を `docs/add-team-note` にします。
5. タイトルと説明に変更内容、確認したことを書き、**Create pull request** を押します。
6. PR画面の **Reviewers** の歯車を押し、作成者以外のメンバーを選びます。選んだ名前が **Reviewers** に表示されたら、その人にPRのURLを共有します。

候補が出ない場合は、相手が招待を承認したか、対象リポジトリでレビューできる権限があるか、PRを操作しているアカウントが正しいかを確認します。

## 4-3. レビューを送信する

1. レビュー担当者はPRを開き、**Conversation** で目的と確認方法を読みます。
2. **Files changed** で、意図したファイルだけが変更されているか、記載内容がチームで決めたルールに沿っているかを確認します。気になる行には、行の横に表示される **+** からコメントできます。
3. **Review changes** を開き、次のいずれかを選んで **Submit review** を押します。GitHubの表示によっては **Finish your review** から送信します。

| 選択肢 | 使う場面 |
|---|---|
| **Comment** | 質問や、承認・修正依頼を伴わない意見を伝える |
| **Approve** | 内容を確認し、取り込んでよいと伝える |
| **Request changes** | 取り込む前に直してほしい点を伝える |

修正が必要な場合、PRを作った人は同じ作業ブランチで修正し、commitしてpushします。既存のPRが更新されるので、コメントに対応内容を返信し、もう一度確認を依頼します。

## 4-4. マージして結果を確認する

権限を持つ担当者はレビュー結果とマージ条件を確認し、PR画面でチームが決めたマージ方法（例：**Merge pull request → Confirm merge**）を選びます。

- PRが **Merged** になり、**Conversation** にレビューが残っていることを確認します。
- リポジトリの **Code** タブで `main` を選び、`team-note.md` を開きます。
- 各自のPCで、作業中の変更がないことを確認してからローカルの `main` を更新します。

```bash
git status
git switch main
git pull --ff-only
```

[既存教材のチーム開発の基本](https://github.com/study-team-117/Github-study/blob/main/docs/03-team.md)

[← 03 権限の設定](03-permissions.md) ｜ [目次に戻る](../README.md#補足資料の目次)
