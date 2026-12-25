from termcolor import cprint
import platform
from time import sleep
from psutil import disk_usage
import os
from sys import exit

os.system('color')
ossys = platform.system()

commandon = ['','SYS_CashC', 'SYS_CashD', 'SYS_CashE', 'SYS_Model', 'help', 'version', 'stop']
#Получение информации о существовании дисков
pathC = os.path.exists("C:\\")
pathD = os.path.exists("D:\\")
pathE = os.path.exists("E:\\")
#Получение информации о занятости места дисков и приобразование исходных данных в ГБ
while True:

    if pathC == True:
        CCash = disk_usage('C:\\')
        CCash = CCash[1]
        CCash = CCash // 1000000000
    if pathD == True:
        DCash = disk_usage('D:\\')
        DCash = DCash[1]
        DCash = DCash // 1000000000
    if pathE == True:
        ECash = disk_usage('E:\\')
        ECash = ECash[1]
        ECash = ECash // 1000000000

    #Обработчик команд
    sleep(0.10)
    command = input()
    if command not in commandon:
        cprint('Ошибка!', 'red')
    elif command == 'help':
        cprint('SYS_CashC - Показать занятость диска C (ГБ)', 'yellow')
        cprint('SYS_CashD - Показать занятость диска D (ГБ)', 'yellow')
        cprint('SYS_CashE - Показать занятость устройсва E (ГБ) (E накопителем может служить внешнее устройсво наприер флешка)', 'yellow')
        cprint('SYS_Model - Показать название операционной системы', 'yellow')
        cprint('version - Показать версию SDI', 'yellow')
        cprint('stop - Завершить работу программы', 'yellow')
    elif command == 'SYS_CashC' and pathC == True:
        cprint(f'На диске C на данный момент забито: {CCash} ГБ', 'yellow')
    elif command == 'stop':
        exit()
    elif command == 'SYS_Model':
        cprint(f'Ваша Операционная система на данном ПК: {ossys}', 'yellow')
    elif command == 'SYS_CashD' and pathD == True:
        cprint(f'На данный момент на вашем D диске забито {DCash} ГБ', 'yellow')
    elif command == 'SYS_CashE' and pathE == True:
        cprint(f'На вашем E накопителе на данный момент забито {ECash} ГБ', 'yellow')
    elif command == 'version':
        cprint('Версия: 0.0.2 (Alpha)', 'yellow')

    #Обработка ошибок
    if command == 'SYS_CashC' and pathC != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')
    elif command == 'SYS_CashD' and pathD != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')
    elif command == 'SYS_CashE' and pathE != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')