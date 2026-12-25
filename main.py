from termcolor import cprint
import platform
from time import sleep
from psutil import disk_usage
import os
from sys import exit

os.system('color')
ossys = platform.system()

commandon = ['','SYS_CashC', 'SYS_CashD', 'SYS_CashE', 'SYS_Model', 'SYS_FreeC', 'SYS_FreeD', 'SYS_FreeE', 'SYS_TotalC', 'SYS_TotalD', 'SYS_TotalE', 'help', 'version', 'stop']
#Obtaining information about the existence of disks
pathC = os.path.exists("C:\\")
pathD = os.path.exists("D:\\")
pathE = os.path.exists("E:\\")
#Obtaining information about disk space usage and converting the source data into gigabytes.
while True:

    if pathC == True:
        CCash = disk_usage('C:\\')
        CCash = CCash[1]
        CCash = CCash // 1073741824
    if pathD == True:
        DCash = disk_usage('D:\\')
        DCash = DCash[1]
        DCash = DCash // 1073741824
    if pathE == True:
        ECash = disk_usage('E:\\')
        ECash = ECash[1]
        ECash = ECash // 1073741824

#Obtaining information about the available disk space and converting the source data into gigabytes.

    if pathC == True:
        Cfree = disk_usage('C:\\')
        Cfree = Cfree[2]
        Cfree = Cfree // 1073741824
    if pathD == True:
        Dfree = disk_usage('D:\\')
        Dfree = Dfree[2]
        Dfree = Dfree // 1073741824
    if pathE == True:
        Efree = disk_usage('E:\\')
        Efree = Efree[2]
        Efree = Efree // 1073741824

#Obtaining information about the total disk space and converting the source data into gigabytes.

    if pathC == True:
        Ctotal = disk_usage('C:\\')
        Ctotal = Ctotal[0]
        Ctotal = Ctotal // 1073741824
    if pathD == True:
        Dtotal = disk_usage('D:\\')
        Dtotal = Dtotal[0]
        Dtotal = Dtotal // 1073741824
    if pathE == True:
        Etotal = disk_usage('E:\\')
        Etotal = Etotal[0]
        Etotal = Etotal // 1073741824

    #Command handler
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
        cprint('SYS_FreeC - Показать свободное место диска C (ГБ)', 'yellow')
        cprint('SYS_FreeD - Показать свободное место диска D (ГБ)', 'yellow')
        cprint('SYS_FreeE - Показать свободное место устройства E (ГБ)', 'yellow')
        cprint('SYS_TotalC - Показать общее место диска C (ГБ)', 'yellow')
        cprint('SYS_TotalD - Показать общее место диска D (ГБ)', 'yellow')
        cprint('SYS_TotalE - Показать общее место устройства E (ГБ)', 'yellow')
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
    elif command == 'SYS_FreeC' and pathC == True:
        cprint(f'На вашем диске C свободно {Cfree} ГБ', 'yellow')
    elif command == 'SYS_FreeD' and pathD == True:
        cprint(f'На вашем диске D свободно {Dfree} ГБ', 'yellow')
    elif command == 'SYS_FreeE' and pathE == True:
        cprint(f'На вашем накопителе E свободно {Efree} ГБ', 'yellow')
    elif command == 'SYS_TotalC' and pathC == True:
        cprint(f'Общая память вашего C диска составляет {Ctotal} ГБ', 'yellow')
    elif command == 'SYS_TotalD' and pathD == True:
        cprint(f'Общая память вашего D диска составляет {Dtotal} ГБ', 'yellow')
    elif command == 'SYS_TotalE' and pathE == True:
        cprint(f'Общая память вашего E накопителя составляет {Etotal} ГБ', 'yellow')
    
    elif command == 'version':
        cprint('Версия: 0.0.3 (Alpha)', 'yellow')

    #Error handling
    if command == 'SYS_CashC' and pathC != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')
    elif command == 'SYS_CashD' and pathD != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')
    elif command == 'SYS_CashE' and pathE != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')
    elif command == 'SYS_FreeC' and pathC != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')
    elif command == 'SYS_FreeD' and pathD != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')
    elif command == 'SYS_FreeE' and pathE != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')
    elif command == 'SYS_TotalC' and pathC != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')
    elif command == 'SYS_TotalD' and pathD != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')
    elif command == 'SYS_TotalE' and pathE != True:
        cprint('На вашем ПК отсутвует выбранный диск', 'red')