name = "Мини Гриша"
appearance = "маленький человек с зелеными глазами и черными волосами"
hunger = 50
cleanliness = 85
happiness = 60
energy = 40
room = "Ванная"
outfit = "без одежды"
print("Привет! Меня зовут", name)
print("Я хочу кушать, моя сытость сейчас", hunger, "из 100")
print("Я нахожусь сейчас в:",room)
player_name = input("Как тебя зовут?")
gender_choice = input("Выбери свой пол: 1 - мужской, 2 - женский")
if gender_choice == "2":
		ending = "а"
else:
		ending = ""

while True:
	print(f"Имя: {name} | Сытость: {hunger} | Счастье: {happiness}")
	choice = input("0 - выйти, 1 - покормить, 2 - уход, 3 - погладить, 4 - сменить комнату, 5 - сделать подарок, 6 - сменить одежду, 7 - заняться хобби")
	if choice == "1":
		print("Чем покормить? 0 - выход, 1 - яблоко, 2 - шашлык, 3 - торт")
		food = input("Выбери еду: ")
		if food == "1":
			hunger = hunger + 10
			happiness = happiness + 15
			energy = energy + 20
			print("Вкусное яблоко, я рад.")
		elif food == "2":
		    hunger = hunger +30
		    happiness = happiness +20
		    energy = energy + 30
		    print(f"Вкуснятина! Теперь моя сытость: {hunger}")
		elif food == "3":
			hunger = hunger + 10
			happiness = happiness - 15
			energy = energy - 5
			print("Слишком сладкое...")
		else:
			print("Такой еды в холодильнике нет!")
	elif choice == "2":
		clean = input("Как ухаживать за мной? 0 - выход, 1 - расчесать, 2 - помыть, 3 - подстричь волосы")
		if clean == "1":
			cleanliness = cleanliness + 5
			happiness = happiness + 3
			print("Ты аккуратно расчесываешь меня.")
		elif clean == "2":
			cleanliness = cleanliness + 20
			happiness = happiness + 30
			print("Ура! Мне так нравится купаться вместе с тобой!")
		elif clean == "3":
			cleanliness = cleanliness + 10
			happiness = happiness + 15
			print("Наконец-то новая стрижка!")
		else:
			print("Так делать нельзя!")
	elif choice == "3":
		pat = input("Куда погладить? 0 - выход, 1 - по голове, 2 - по лицу, 3 - по телу")
		if pat == "1":
			happiness = happiness + 10
			print("Ах, как приятно!")
		elif pat == "2":
			happiness = happiness + 20
			print("Ой, неловко как-то...")
		elif pat == "3":
			happiness = happiness + 5
			print("Щекотно!")
	elif choice == "4":
		rooms = input("0 - выход, 1 - Спальня, 2 - Кухня, 3 - Гостинная")
		if rooms == "1":
			energy = energy + 50
			print("Что ж, время готовиться ко сну")
		elif rooms == "2":
			hunger = hunger - 20
			print("Пора готовить еду!")
		elif rooms == "3":
			happiness = happiness + 20
			print("Хочу посмотреть с тобой фильм.")
		else:
			print("Нее, так не пойдет!)")			
	elif choice == "5":
		gift = input("Что подарить? 0 - выход, 1 - игрушку, 2 - открытку, 3 - компьютер")
		if gift == "1":
			happiness = happiness + 10
			print("Спасибо, я всегда буду хранить эту игрушку с собой.")
		elif gift == "2":
			happiness = happiness + 40
			print(f"Ты сделал{ending} это для меня? Это так приятно. Теперь мое счастье: {happiness}")
		elif gift == "3":
			happiness = happiness + 20
			print(f"Теперь я смогу сделать своего тамагочи! Мое счастье теперь: {happiness}")
	elif choice == "0":
			print("Пока-пока!")
			break



