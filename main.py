"""遅刻の言い訳を、目覚ましとの敗北会見として描く一文のプログラム。

このエントリーは make.fun のバウンティ
「The Funniest One-Line Excuse for Being Late」に向けたもので、
上司にも先生にも友人にもそのまま送れる、短い遅刻の言い訳を競う。

発想の核は「目覚ましは悪くない」という逆転である。
アラームは完璧に仕事をしたのに、語り手はスヌーズボタンと
九分間の記者会見を開いてしまい、そこで負けたのだという。
機械の故障ではなく、自分の交渉力の敗北として語ることで、
言い訳が言い逃れではなく小さな自白として読めるようになる。

九分という数字はスヌーズの標準的な間隔であり、
「あと九分だけ」の積み重ねが遅刻になる日常感を担っている。
このプログラムは一文を保持し、敗北の相手がスヌーズボタンで
あることと、会見という比喩が保たれていることを確かめてから
/output/entry.txt へ書き出す。
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late — my alarm did its job perfectly, I just held "
    "a nine-minute press conference with the snooze button and lost."
)


def press_conference_opponent(text: str) -> str:
    """記者会見の相手――敗北を認める交渉相手を取り出す。

    単なる部分文字列の有無ではなく、with の後ろに現れる相手を
    切り出すことで、負けた相手がスヌーズボタンであることを
    構造として確認する。相手が人間に置き換わった文は、
    機械相手に負けたという本作の情けなさが消えるため別物になる。
    """
    lowered = text.lower()
    start = lowered.index(" with ") + len(" with ")
    end = lowered.index(" and lost", start)
    return lowered[start:end].strip()


def alarm_is_innocent(text: str) -> bool:
    """目覚ましが無実であることが、言い訳の前提として宣言されているかを見る。"""
    return "my alarm did its job perfectly" in text.lower()


def snooze_minutes(text: str) -> int:
    """会見の長さを分単位で返す。スヌーズ一回分の九分が遅刻の単位になる。"""
    return 9 if "nine-minute" in text.lower() else 0


def reads_like_a_real_text(text: str) -> bool:
    """実際に送るメッセージらしく、一文で完結しているかを見る。

    遅刻の連絡は長い説明ほど嘘らしくなる。このバウンティの
    一文は、謝罪で始まり敗北の告白で終わる一続きの文として
    届いてこそ、受け取った側が笑って許せる形になる。
    """
    return text.count(".") == 1 and "\n" not in text.strip()


def main() -> None:
    assert press_conference_opponent(ENTRY) == "the snooze button", "the defeat must be against the snooze button"
    assert alarm_is_innocent(ENTRY), "the alarm must be declared innocent before the confession"
    assert snooze_minutes(ENTRY) == 9, "one snooze interval is the unit of this lateness"
    assert ENTRY.startswith("Sorry I'm late"), "the line must open as a message you would actually send"
    assert ENTRY.rstrip().endswith("and lost."), "the confession of defeat must close the line"
    assert reads_like_a_real_text(ENTRY), "the excuse must stay a single sendable line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
