import telebot
from config import *
from logic import *

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def handle_start(message):
    bot.send_message(message.chat.id, "Привет! Я бот, который может показывать города на карте. Напиши /help для списка команд.")

@bot.message_handler(commands=['help'])
def handle_help(message):
    bot.send_message(message.chat.id, '''Доступные команды:
                      /start - Приветствие
                      /help - Меню доступных команд
                      /show_city - Отрисовка города по твоему запросу (убедись, что он у тебя есть в списке)
                      /show_my_cities - Выводит и отрисовывает все города в твоём списке
                      /remember_city - Доювляет город к твоему списку (название писать на английском)''')
    # Допиши команды бота


@bot.message_handler(commands=['show_city'])
def handle_show_city(message):
    if message.text.split() == len(3):
        city_name = message.text.split()[1]
        if message.text.split()[2]:
            color = message.text.split()[2]
        else:
            color = "r"
    if message.text.split() == len(4):
        city_name = message.text.split()[1,2]
        if message.text.split()[2]:
            color = message.text.split()[3]
        else:
            color = "r"
    if city_name in manager.select_cities(message.user_id):
        bot.send_photo(message.chat.id, manager.create_graph(city_name, city_name, color))
    else:
        bot.send_message(message.chat.id, 'Такого города у тебя нет!')
        
    # Реализуй отрисовку города по запросу


@bot.message_handler(commands=['remember_city'])
def handle_remember_city(message):
    user_id = message.chat.id
    city_name = message.text.split()[-1]
    if manager.add_city(user_id, city_name):
        bot.send_message(message.chat.id, f'Город {city_name} успешно сохранен!')
    else:
        bot.send_message(message.chat.id, 'Такого города я не знаю. Убедись, что он написан на английском!')

@bot.message_handler(commands=['show_my_cities'])
def handle_show_visited_cities(message):
    cities = manager.select_cities(message.chat.id)
    # Реализуй отрисовку всех городов
    for i in cities:
        bot.send_photo(message.chat.id, manager.create_graph(i, i, 'red'))


if __name__=="__main__":
    manager = DB_Map(DATABASE)
    bot.polling()
