from googletrans import Translator

translator = Translator()

def process_numbers(a, b, c):
    nums = [a, b, c]
    result = []
    for x in nums:
        if x > 0:
            result.append(int(x ** 3))  
        else:
            result.append(0)
    return result

def compare_positive(nums):
    positives = [x for x in nums if x > 0]
    if len(positives) < 2:
        return "Недостатньо додатніх чисел"
    positives.sort()
    return " < ".join(map(str, positives))

def translate_text(text, lang):
    try:
        translated = translator.translate(text, dest=lang)
        return translated.text
    except:
        return text