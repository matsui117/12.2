# 12.2 GitHubを使ったチーム開発

## リポジトリの概要

12月2日の学習で使う、GitHubを用いたチーム開発の補足教材です。

## 学習目標

- チームで使うリポジトリを作成し、公開範囲と初期ファイルを選べる。
- メンバーをCollaborator（共同作業者）として招待し、参加状況と権限を確認できる。
- 作業ブランチからPRを作成し、別のメンバーのレビューを経て `main` にマージできる。

## 補足資料の目次

| 章番号 | タイトル | 学習内容 |
|---|---|---|
| 01 | [リポジトリの作成](docs/01-repository.md) | リポジトリ名、公開範囲、README・.gitignore・Licenseの設定 |
| 02 | [Collaboratorの設定](docs/02-collaborator.md) | メンバーの招待、承認、参加状況の確認 |
| 03 | [権限の設定](docs/03-permissions.md) | 所有者と共同作業者の権限、`main` に取り込むルール |
| 04 | [Reviewerの設定](docs/04-reviewer.md) | PRの作成、レビュー依頼、修正、マージ |

- [補足資料：VSCodeでの操作方法](docs/supplement/vscode.md)
- [補足資料：VSCodeからのリポジトリ作成と公開](docs/supplement/vscode-publish.md)

## 操作方法の対応表

チームの設定とPRの操作はGitHubのブラウザ画面で行います。ブランチ操作、編集、変更の反映、コンフリクト解消は、作業しやすい方法を選べます。VSCodeの拡張機能は不要です。

| 操作 | GitHubのブラウザ画面 | VSCodeの標準機能 |
|---|---|---|
| リポジトリの作成 | [作成手順（基本）](docs/01-repository.md) | [作成と公開（独立した補足資料）](docs/supplement/vscode-publish.md) |
| Collaboratorの招待・承認 | [招待と承認](docs/02-collaborator.md) | GitHubをブラウザで開く |
| 権限設定 | [権限の確認と設定](docs/03-permissions.md) | GitHubをブラウザで開く |
| ブランチの作成・切り替え | [ブランチの操作](docs/exercise-workflow.md#1-作業ブランチを作成する) | [ブランチの操作](docs/supplement/vscode.md#ブランチを作成切り替える) |
| コードの編集 | [ファイルの編集](docs/exercise-workflow.md#2-ファイルを編集する) | [ファイルの編集](docs/supplement/vscode.md#ファイルを編集する) |
| 変更のコミット・反映 | [GitHub上でコミット](docs/exercise-workflow.md#3-変更をコミットして反映する) | [コミットとpush](docs/supplement/vscode.md#コミットpushpull) |
| PRの作成・Reviewerの設定 | [PR作成とレビュー依頼](docs/04-reviewer.md#4-2-prを作ってレビューを依頼する) | GitHubをブラウザで開く |
| レビュー・マージ | [レビュー](docs/04-reviewer.md#4-3-レビューを送信する)・[マージ](docs/04-reviewer.md#4-4-マージして結果を確認する) | GitHubをブラウザで開く |
| コンフリクトの解消 | [PR画面での解消](docs/exercise-workflow.md#6-コンフリクトを解消する) | [マージエディターでの解消](docs/supplement/vscode.md#コンフリクトを解消する) |

## 当日の演習

プログラミングの穴埋め問題を題材に、作業ブランチの作成からレビュー、コンフリクトの解消までを体験します。

[当日の演習の進め方（ブラウザ・VSCode）](docs/exercise-workflow.md)

## 参考資料

- [GitHub-study](https://github.com/study-team-117/Github-study)
- [GitHub-study 03 チーム開発の基本](https://github.com/study-team-117/Github-study/blob/main/docs/03-team.md)
- [GitHub Docs](https://docs.github.com/ja)
