"""割り勘を計算する小さなプログラム"""


def split_bill(total, people):
    """1人あたりの金額と、余りの金額を返す"""
    if people <= 0:
        raise ValueError("人数は1人以上にしてください")
    return total // people, total % people


def apply_discount(total, percent):
    """percent% 割引した後の金額を返す"""
    return total * (100 - percent) // 100


if __name__ == "__main__":
    per_person, rest = split_bill(10000, 3)
    print(f"1人 {per_person}円、余り {rest}円")