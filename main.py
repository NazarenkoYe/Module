from Module1 import process_numbers, compare_positive, translate_text
import os

def read_data():
    if not os.path.exists("MyData.txt"):
        return None
    try:
        with open("MyData.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
            nums = list(map(float, lines[0].strip().split()))
            lang = lines[1].strip()
            if len(nums) != 3:
                return None
            return nums, lang
    except:
        return None

def write_data(nums, lang):
    with open("MyData.txt", "w", encoding="utf-8") as f:
        f.write(" ".join(map(str, nums)) + "\n")
        f.write(lang)

def format_number(x):
    if x == int(x):
        return str(int(x))
    return str(x)

def main():
    data = read_data()
    if data is None:
        nums = list(map(float, input("Введіть три числа a, b, c: ").split()))
        lang = input("Введіть мову: ")
        write_data(nums, lang)
        return

    nums, lang = data
    print(translate_text("Мова:", lang), lang)
    print(translate_text("Три числа a, b, c:", lang), *map(format_number, nums))

    result = process_numbers(*nums)
    print(translate_text(
        "Додатні возвести в куб, а від’ємні замінити на 0, порівняти додатні числа:", lang
    ))
    print(*map(format_number, result))

    comp = compare_positive(result)
    print(comp)

if __name__ == "__main__":
    main()