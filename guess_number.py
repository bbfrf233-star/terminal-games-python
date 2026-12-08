import random


def play_game():
  secret = random.randint(1, 10)
  attempts = 0

  print("Я загадал число от 1 до 10. Попробуй угадать!")

  while True:
    raw_input = input("Твой вариант (1-10): ").strip()

    try:
      guess = int(raw_input)
    except ValueError:
      print("Ошибка: введи целое число!")
      continue

    if guess < 1 or guess > 10:
      print("Число должно быть от 1 до 10!")
      continue

    attempts += 1

    if guess < secret:
      print("Больше!")
    elif guess > secret:
      print("Меньше!")
    else:
      print(f"Угадал за {attempts} попыток!")
      break


if __name__ == "__main__":
  play_game()