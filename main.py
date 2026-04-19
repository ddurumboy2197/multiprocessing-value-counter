import multiprocessing
import time

def oshirish(hisoblagich, qiymat):
    for i in range(100000):
        hisoblagich.value += qiymat

if __name__ == "__main__":
    hisoblagich = multiprocessing.Value('i', 0)  # 'i' - integer, 'd' - double, 'b' - boolean

    processlar_soni = 5
    qiymat = 1

    processlar = []
    for i in range(processlar_soni):
        p = multiprocessing.Process(target=oshirish, args=(hisoblagich, qiymat))
        processlar.append(p)
        p.start()

    for p in processlar:
        p.join()

    print(hisoblagich.value)
```

Kodda biz `multiprocessing.Value` yordamida umumiy hisoblagichni yaratib, keyin 5 ta jarayonni yaratib, har bir jarayon umumiy hisoblagichni oshiradi. Natijani chiqarib ko'ramiz.
