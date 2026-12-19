class Pet:
	def __init__(self, name):
		self.name = name 
		self.hunger = 50
		self.happiness = 60
		self.cleanliness = 85
		self.appearance = "маленький человек с зелеными глазами и черными волосами"
		self.energy = 40
		self.room = "Ванная"
		self.outfit = {
			"верх": "нет",
			"низ": "нет",
			"головной убор": "нет",
			"обувь": "нет"
		}
	def choose_options(self, question, options):
		choice = input(question)
		if choice in options:
			return options[choice]
		else: 
			print("Так делать нельзя!")
			return None
	def pat(self):
		options = {
			"1": (10, "Мне приятно!"),
			"2": (30, "Ой, неловко..."),
			"3": (20, "Это щекотно!"),
		}
		result = self.choose_options("Куда погладить? 1 - по голове, 2 - по лицу, 3 - по телу", options)

		if result:
			happy_add, text = result
			self.happiness += happy_add
			print(text)
	def gift(self):
		options = {
			"1": (15, "Эта игрушка милая!"),
			"2": (25, f"Ого, ты сделал{ending} эту открытку для меня! Спасибо, мне приятно."),
			"3": (20, "Теперь я смогу сделать своего тамагочи!")
		}
		result = self.choose_options("Что подарить? 1 - игрушку, 2 - открытку, 3 - компьютер", options)

		if result:
			happy_add, text = result
			self.happiness += happy_add
			print(text)
	def care(self):
		options = {
			"1": (10, 10, "Мне нравится быть чистым."),
			"2": (30,20, "Ура! Мне так нравится купаться с тобой!"),
			"3": (20, 15, "Наконец-то новая стрижка!")
		}
		result = self.choose_options("Как ухаживать за мной? 1 - расчесать, 2 - помыть, 3 - подстричь волосы", options)

		if result:
			clean_add, happy_add, text = result
			self.cleanliness += clean_add
			self.happiness += happy_add
			print(text)
	def feed(self):
		options = {
			"1": (5, 15, 10, "Вкусное яблоко!"),
			"2": (30, 30, 30, "Вкуснятина!"),
			"3": (5, -10, -5, "Слишком сладкое...")
		}
		result = self.choose_options("Чем покормить? 1 - яблоко, 2 - шашлык, 3 - торт", options)

		if result:
			hunger_add, happy_add, energy_add, text = result
			self.hunger += hunger_add
			self.happiness += happy_add
			self.energy += energy_add
			print(text)
	def rooms(self):
		options = {
			"1": ("Спальня", "Пора спатки!"),
			"2": ("Кухня", "Время готовить еду!"),
			"3": ("Гостинная", "Хочу посмотреть с тобой фильм.")
		}
		result = self.choose_options("Куда пойти? 1 - Спальня, 2 - Кухня, 3 - Гостинная", options)
		
		if result:
			new_room, text = result
			self.room = new_room
			print(text)
	def dressup(self):
		categories = {
			"1": ("верх", {
				"1": ("футболка", 20, "Удобная футболка!"),
				"2": ("рубашка", 10, "Какой модный!"),
				"3": ("кофта", 15, "В ней так тепло!")
		}),
			"2": ("низ", {
				"1": ("джинсы", 15, "Пойдем гулять?"),
				"2": ("шорты", 10, "Отлично для лета!"),
				"3": ("брюки", 20, "Выглядит стильно!")
		}),
			"3": ("головной убор", {
				"1": ("панама", 20, "Мне нравится!"),
				"2": ("шапка", 10, "Ого, в ней жарко."),
				"3": ("кепка", 15, "Я такой крутой!")
		}),
			"4": ("обувь", {
				"1": ("ботинки", 10,"На прогулку!"),
				"2": ("тапочки", 15, "Комфорт и уют."),
				"3": ("берцы", 20, "Идем в поход!")
		})


				}
		cat_result = self.choose_options("Во что меня оденем? 1 - верх, 2 - низ, 3 - головной убор, 4 - обувь", categories)
		if cat_result:
			part, items = cat_result

			item_result = self.choose_options("Выбери вещь (1, 2 или 3):", items)
			if item_result:
				cloth, happy_add, text = item_result
				self.outfit[part] = cloth
				self.happiness += happy_add
				print(text)
	def sleep(self):
		options = {
			"1": (50, "Хррр"),
			"2": (-5, "Ну и ладно!")
		}
		result = self.choose_options("Лечь спать? 1 - да, 2 - нет", options)
		if result:
			energy_add, text = result
			self.energy += energy_add
			print(text)
grisha = Pet("Мини Гриша")
print("Привет! Меня зовут", grisha.name)
print("Я хочу кушать, моя сытость сейчас", grisha.hunger, "из 100")
print("Я нахожусь сейчас в:", grisha.room)
player_name = input("Как тебя зовут?")
gender_choice = input("Выбери свой пол: 1 - мужской, 2 - женский")
if gender_choice == "2":
		ending = "а"
else:
		ending = ""

while True:
	print(f"Имя:{grisha.name} | Сытость: {grisha.hunger} | Счастье: {grisha.happiness}")
	choice = input("0 - выйти, 1 - покормить, 2 - уход, 3 - погладить, 4 - сменить комнату, 5 - сделать подарок, 6 - сменить одежду, 7 - лечь спать")
	if choice == "1":
		grisha.feed()
	elif choice == "2":
		grisha.care()
	elif choice == "3":
		grisha.pat()
	elif choice == "4":
		grisha.rooms()
	elif choice == "5":
		grisha.gift()
	elif choice == "6":
		grisha.dressup()
	elif choice == "7":
		grisha.sleep()
	elif choice == "0":
		print("Пока-пока!")
		break