'''class ZeroPoints(BaseException):
    def __str__(self):
        return 'Не можна додати 0 балів'

def Math ():
    Math = [11, 12, 8, 7, 10, 12, 1, 4, 0]
    relust = 0

    for n in Math:
        if n==0:
            raise ZeroPoints

        relust+=n


try:
    Math()
except ZeroPoints as e:
    print(e)
    print('Помилка через додавання 0 балів!')
except BaseException as e:
    print('Якась певна помилка!')
'''

words = ['apple',  'banana', 'avokado', 'tomato']
try:
    index = int(input('Введіть індекс:'))
    word = words[index]
    print('Слово за індексом', index, ':', word)
except IndexError:
    print('Помилка: Вказаний індекс перевищує довжину списка.')
except ValueError:
    print('Помилка: Введений індекс не є чилом')


