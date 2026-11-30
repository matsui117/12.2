# 03 権限の設定

[← 02 Collaboratorの設定](02-collaborator.md) ｜ [目次に戻る](../README.md#補足資料の目次) ｜ [04 Reviewerの設定 →](04-reviewer.md)

> **この章の目標**　リポジトリの所有者と共同作業者ができる操作を確認し、チームの作業ルールを決める。

## 3-1. 個人アカウントのリポジトリ

この教材の `team-practice` では、**所有者** と **Collaborator** の権限を確認します。

| 操作 | 所有者 | Collaborator |
|---|---|---|
| 閲覧・clone | できる | 招待承認後にできる |
| 作業ブランチのpush・PRの作成 | できる | できる |
| PRのマージ | リポジトリのルールを満たせばできる | リポジトリのルールを満たせばできる |
| 招待、アクセス権の削除、リポジトリ設定の変更 | できる | 所有者に依頼する |

個人アカウントが所有するPrivateリポジトリでは、Collaboratorに読み取り専用の権限を割り当てることはできません。招待前に、作業ブランチへpushできる権限を渡してよい相手か確認します。

## 3-2. Organizationのリポジトリ

Organization（組織）では、個人またはチームにリポジトリの役割を割り当てられます。以下は標準の役割です。

| 役割 | 主な用途 |
|---|---|
| **Read** | 内容を閲覧・cloneする |
| **Triage** | 書き込み権限を持たずにIssueやPRを整理する |
| **Write** | 作業ブランチをpushし、条件を満たしたPRをマージする |
| **Maintain** | リポジトリを日常的に管理する |
| **Admin** | アクセス権やリポジトリ設定を管理する |

共同開発で作業ブランチをpushする人には通常 **Write** が必要です。Organizationで練習する場合は、管理できる人が **Settings → Collaborators and teams** などのアクセス管理画面で役割を確認します。チーム経由でも権限が付くため、表示されるアクセス元も確認します。

## 3-3. mainに取り込むルールを決める

1. 各自が作業ブランチで変更を作り、`main` に取り込むときはPRを使います。
2. PRを作った人が別のメンバーにレビューを依頼します。
3. 誰がマージするかをチームで決めます。この練習では、レビューと修正が完了したら所有者がマージします。

この練習では上記をチームの約束として運用します。GitHub上で必須にできる環境では、管理者が **Settings → Rules → Rulesets** または **Settings → Branches** で `main` を対象にし、PR経由の変更と承認1件を必須にできます。ブランチ保護の利用可否は、公開範囲やGitHubのプランに依存します。

[Organizationの役割](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization) ｜ [保護されたブランチ](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

[← 02 Collaboratorの設定](02-collaborator.md) ｜ [目次に戻る](../README.md#補足資料の目次) ｜ [04 Reviewerの設定 →](04-reviewer.md)
