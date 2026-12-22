from collections import Counter


def count_words(text):
    """统计一段英文中出现频率最高的 5 个单词"""
    words = text.lower().split()
    return Counter(words).most_common(5)


if __name__ == "__main__":
    text = input("输入一段英文：")
    for word, n in count_words(text):
        print(f"{word}: {n} 次")