import threading
import time

def first_func(vazifa_nomi):
    print(f'{vazifa_nomi} bajarilmoqda...')
    time.sleep(2)
    print(f'{vazifa_nomi} tugatildi.')

def second_func(vazifa_nomi):
    print(f'{vazifa_nomi} bajarilmoqda...')
    time.sleep(3)
    print(f'{vazifa_nomi} tugatildi.')

def third_func(vazifa_nomi):
    print(f'{vazifa_nomi} bajarilmoqda...')
    time.sleep(1)
    print(f'{vazifa_nomi} tugatildi.')

f1 = threading.Thread(target=first_func, args=("qo'lni yuvish",))
f2 = threading.Thread(target=second_func, args=("idishlarni yuvish",))
f3 = threading.Thread(target=third_func, args=("choy quyish",))

f1.start()
f2.start()
f3.start()

f1.join()
f2.join()
f3.join()