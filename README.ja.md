# 非重複符号は、どの長さでどれだけ作れるか

[論文PDF](paper.pdf) · [Geminiで推敲](REVIEW.md) · [この版の DOI](https://doi.org/10.5281/zenodo.24690063) · [English](README.md) · [先行研究と原文](related-work.md)

[統合稿 PDF](integrated/paper.pdf) · [TeX と検証手順](integrated/README.md)

全語長での漸近構成、最小アルファベット閾値、長さ7・8の全例外分類を、cs.IT の投稿候補1本にまとめました。

## 関連論文

主論文は語長を伸ばしたときの最適な先頭定数を達成する構成を与えます。閾値論文は語長を固定して文字数を変え、二次項論文は再び語長を伸ばしたときの構成の密度を詳しく評価します。

- [アルファベットの最小閾値](https://github.com/Crazykimwipe/non-overlapping-code-thresholds/blob/main/README.ja.md) · [版別 DOI](https://doi.org/10.5281/zenodo.24690071). 語長を固定したとき、単純な分割構成が常に最適になる最小の文字数を決定します。
- [正の対数補正](https://github.com/Crazykimwipe/non-overlapping-codes-second-order/blob/main/README.ja.md) · [版別 DOI](https://doi.org/10.5281/zenodo.24690069). アルファベットを固定し、極限密度に対して正の対数補正をもつ符号を構成します。

## 概要

0 と 1 の列でメッセージを送り続けるとき、途中から読み始めてもメッセージの境界を識別したい。そこで「ある符号語の先頭の何文字かが、どの符号語の末尾とも一致しない」という条件を課します。比べるのは 1 文字以上、符号語の長さ未満の部分で、同じ符号語どうしも対象です。この条件で、長さ $n$ の異なるメッセージをいくつ使えるでしょうか。

使える文字の種類を $q$、最大メッセージ数を $S_n(q)$ とすると、固定したすべての $q\ge2$ について

$$
\lim_{n\to\infty}\frac{nS_n(q)}{q^n}=\frac{q-1}{qe}
$$

が成り立ちます。今回、十分に大きいどの長さでも右辺に達する具体的な符号を与えました。二進なら約 $2^n/(2en)$ 語です。Blackburn の上限と合わせると、先頭の定数まで決まります。[上限の原論文](https://arxiv.org/html/2611.21913v2#S1)

2024年の *IEEE Transactions on Information Theory* 論文では、長さが 2 のべきから離れたときに従来の構成を漸近的に改善できるかと問われています。そこで例示された長さのうち $n_j=\lfloor\sqrt2\,2^j\rfloor$ では、長さごとに最適化した従来法に対して、使える符号語数が漸近的に **約 5.51% 増えます**。この割合は両構成の符号語数の比です。[問題が書かれた第 VII 節](https://arxiv.org/html/2211.10309v4#S7) · [従来法の定量評価](https://arxiv.org/html/1804.05371v1#S4)

仕組みは、符号語の先頭に置く短い目印を複数用意することです。目印どうしがずれて重ならないように作り、その種類数を調節して、ランダムな位置に目印が出る確率を $1/n$ に近づけます。さらに、目印が途中に再登場する語と、目印の冒頭で終わる語を除きます。この規則で残る語数を厳密に数えられます。

| 二進の符号長 $n$ | 今回の構成の $n\lvert C\rvert/2^n$ | 最適化した従来法 |
| ---: | ---: | ---: |
| 181 | 0.17889989 | 0.18055463 |
| 1,448 | 0.18334637 | 0.17540060 |
| 5,792 | 0.18379238 | 0.17464414 |

第4節の一様構成は **すべての $n\ge4096$、$q\ge2$** に同じ誤差定数で適用できます。第6節では、辞書順で同じ接頭辞をもつ語が連続することを使い、末尾から除外すべき語を重複なく数えます。

[初版](https://doi.org/10.5281/zenodo.24688725)の第7節で扱った有限問題は、整数による全計算を本文に収めた独立ノートにしました。新たに、漸近式の二次項と、古典的な構成が最適になり得る長さを扱う論文も公開しています。[アルファベットの閾値・長さ7と8](https://github.com/Crazykimwipe/non-overlapping-code-thresholds) · [二次項の論文](https://github.com/Crazykimwipe/non-overlapping-codes-second-order)

2013年にはすでに、最適値について同じ漸近下限が定理として記載されています。その論文の具体的な構成の証明では、符号長を部分列に沿って選んでいます。今回は異なる構成を与え、すべての十分大きな長さでの下限、誤差、従来法との改善比を証明しました。本稿は査読前のプレプリントです。[2013年の証明](https://arxiv.org/html/1209.0236v2#S4.SS2) · [先行研究の照合記録](related-work.md)

## 手元で確かめる

Python 3.10 以降の標準ライブラリで再現できます。

```sh
python verify.py
python markers.py 2 1448 --compare
python uniform.py --self-test
python uniform.py 256 4096
python length-seven/verify.py
```

有限例の接頭辞・接尾辞の全比較、別の公式による語数の再計算、長さ 7 の整数最適化を含みます。目印の条件から非重複性が従う部分は Lean 4.19.0 でも形式化しました。漸近評価の証明は論文第3・4節にあります。[Lean 証明](formal/MarkerNonOverlap.lean)

発案・公開は独立研究者の Naoki Yoshida（GitHub 名義 Crazykimwipe）、構成・証明・実装・論文作成は OpenAI Codex が担当しました。
