# 02 Collaboratorの設定

[← 01 リポジトリの作成](01-repository.md) ｜ [目次に戻る](../README.md#補足資料の目次) ｜ [03 権限の設定 →](03-permissions.md)

> **この章の目標**　メンバーを招待し、相手が招待を承認してリポジトリにアクセスできることを確認する。

## 2-1. Collaboratorとは

**Collaborator（共同作業者）** は、リポジトリで一緒に作業するためにアクセス権を付与されたユーザーです。個人アカウントが所有するPrivateリポジトリでは、招待を承認したCollaboratorはリポジトリを閲覧・cloneし、作業ブランチをpushできます。

## 2-2. 所有者がメンバーを招待する

1. `team-practice` を開き、**Settings → Collaborators** を選びます。画面によっては **Access** 欄の **Collaborators and teams** などと表示されます。
2. **Add people** を押し、招待する相手のGitHubユーザー名を入力します。
3. 検索結果のユーザー名が本人のものと一致することを確認して選びます。
4. **Add** または **Add ユーザー名 to this repository** を押します。アクセス一覧に招待中の相手が表示されます。

## 2-3. 招待を受けた人が承認する

1. 招待先のGitHubアカウントでログインします。
2. GitHubから届いた招待メールを開き、**View invitation** などのリンクを押します。メールが見つからない場合は迷惑メール欄を確認し、所有者に招待リンクを共有してもらいます。
3. 招待元とリポジトリ名を確認し、**Accept invitation** を押します。
4. リポジトリの **Code** タブを開き、`README.md` が見えることを確認します。

## 2-4. 招待状況を確認する

所有者は **Settings → Collaborators** に戻り、メンバーがアクセス一覧に表示され、招待中の **Pending** 表示が消えたことを確認します。

| 状況 | 確認すること |
|---|---|
| **Pending** のまま | 相手が招待先のアカウントでログインして承認したか確認します。 |
| 招待が見つからない、または期限切れ | ユーザー名を照合します。必要に応じて保留中の招待を取り消し、招待し直します。 |
| Privateリポジトリが404になる | アカウント、招待の承認状況、リポジトリのURLを確認します。 |
| メンバーがチームを離れた | 所有者がアクセス一覧から対象ユーザーを確認し、必要に応じて **Remove** で権限を外します。 |

[GitHub Docsの招待手順](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository)

[← 01 リポジトリの作成](01-repository.md) ｜ [目次に戻る](../README.md#補足資料の目次) ｜ [03 権限の設定 →](03-permissions.md)
