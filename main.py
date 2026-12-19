import random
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
		choice = input(f"\n{question}\n Твой выбор:")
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
			"1": ("верх", "Выбери верх: 1 - футболка, 2 - рубашка, 3 - кофта", {
				"1": ("футболка", 20, "Удобная футболка!"),
				"2": ("рубашка", 10, "Какой модный!"),
				"3": ("кофта", 15, "В ней так тепло!")
		}),
			"2": ("низ", "Выбери низ: 1 - джинсы, 2 - шорты, 3 - брюки", {
				"1": ("джинсы", 15, "Пойдем гулять?"),
				"2": ("шорты", 10, "Отлично для лета!"),
				"3": ("брюки", 20, "Выглядит стильно!")
		}),
			"3": ("головной убор", "Выбери головной убор: 1 - панама, 2 - шапка, 3 - кепка", {
				"1": ("панама", 20, "Мне нравится!"),
				"2": ("шапка", 10, "Ого, в ней жарко."),
				"3": ("кепка", 15, "Я такой крутой!")
		}),
			"4": ("обувь", "Выбери обувь: 1 - ботинки, 2 - тапочки, 3 - берцы", {
				"1": ("ботинки", 10,"На прогулку!"),
				"2": ("тапочки", 15, "Комфорт и уют."),
				"3": ("берцы", 20, "Идем в поход!")
		})
				}
		cat_result = self.choose_options("Во что меня оденем? 1 - верх, 2 - низ, 3 - головной убор, 4 - обувь", categories)
		if cat_result:
			part, item_question, items = cat_result

			item_result = self.choose_options(item_question, items)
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
	def limit_stats(self):
		self.hunger = max (0, min(self.hunger, 100))
		self.energy = max (0, min(self.energy, 100))
		self.happiness = max (0, min(self.happiness, 100))
		self.cleanliness = max (0, min(self.cleanliness, 100))
	def live(self):
		self.hunger -= 4
		self.energy -= 5
		self.happiness -= 7
		self.cleanliness -= 5

		if self.energy <=20:
			self.room = "Спальня"
			self.energy += 15
			print(f"{self.name} совсем выбился из сил и уснул.")
		reactions = [
			(self.happiness <= 20, f"{self.name} сел в уголок, плачет и грустит."),
			(self.hunger <= 20, f"{self.name} пошел на кухню и жалобно просит есть."),
			(self.cleanliness <= 20, f"{self.name} испачкался и чешется. Пора в ванную!!")
			]
		for condition, message in reactions:
			if condition:
				print(message)

		
		chance = random.randint(1, 5)
		if chance == 1:
			self.cleanliness -= 20
			print(f"{self.name} полез в чердак и запылился.")
		elif chance == 2:
			self.happiness += 20
			print(f"{self.name} увидел в окне зверушку и умилился.")
		self.limit_stats()
	def think(self):
		thoughts =[
			"За окном хорошая погода!",
			f"Мне так нравится проводить время с {player_name}",
			"Без тебя мне одиноко..."
		]
		room_thoughts = {
			"Спальня": "Кровать так и манит поваляться...",
			"Ванная": "Мне так нравится купаться с тобой!",
			"Кухня": f"Сразу вспоминаю, как ты готовил{ending} мне еду."
		}
		if self.room in room_thoughts:
			thoughts.append(room_thoughts[self.room])
		if self.outfit["обувь"] == "берцы":
			thoughts.append("В такой обуви мне и лужи не страшны!")
		if self.outfit["головной убор"] == "панама":
			thoughts.append(f"У нас одинаковые панамы, {player_name}.")
		print(f"{self.name} думает: '{random.choice(thoughts)}'")
grisha = Pet("Мини Гриша")
print("Привет! Меня зовут", grisha.name)
print("Я хочу кушать, моя сытость сейчас", grisha.hunger, "из 100")
print("Я нахожусь сейчас в:", grisha.room)
player_name = input("\nКак тебя зовут?\n Твое имя:") 
gender_choice = input("\nВыбери свой пол: 1 - мужской, 2 - женский\n Твой пол:")
if gender_choice == "2":
		ending = "а"
else:
		ending = ""
while True:
	print(f"\nИмя: {grisha.name} | Сытость: {grisha.hunger} | Счастье: {grisha.happiness} | Энергия: {grisha.energy} | Чистота: {grisha.cleanliness}\n")
	choice = input(f"\n0 - выйти, 1 - покормить, 2 - уход, 3 - погладить, 4 - сменить комнату, 5 - сделать подарок, 6 - сменить одежду, 7 - лечь спать\n Твой выбор:")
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
	grisha.live()
	grisha.think()