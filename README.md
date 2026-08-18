# High-Readability Japanese Explainer Skill

複雑なテーマを「内容を薄めずに、異常に読みやすくする」ためのAI向けSkillです。

## 収録内容

- `SKILL.md` — AIが直接参照する本体
- `rubrics/readability_rubric.md` — 100点満点の可読性ルーブリック
- `templates/article_blueprint.md` — 記事設計テンプレート
- `examples/before_after.md` — 一般化した改善例
- `research/analysis.md` — 参照記事の構造分析と根拠
- `research/sources.md` — 調査ソース
- `scripts/readability_check.py` — 日本語文章の簡易メトリクス確認

## 使い方

AIのSkillディレクトリにこのフォルダを置き、`SKILL.md`をSkillとして読み込ませてください。
Skill機構がないAIでは、`SKILL.md`をシステムプロンプト／プロジェクト指示に追加しても使えます。

### 依頼例

- 「この技術記事を、内容を削らず読みやすく書き直して」
- 「初心者向けにこの研究内容を3,000字で解説して」
- 「この原稿の読みにくい箇所を直して。論理は変えないで」

## 設計方針

特定の人物の文体コピーではなく、参照記事から抽出した**構造・認知負荷・情報配置**の原則を一般化しています。そのため、技術記事、社内文書、解説note、教育コンテンツなどに横展開できます。
