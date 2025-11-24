from tkinter import *


def calculate(operation):
  try:
    # 첫 번째와 두 번째 정수를 입력받아 변환합니다.
    num1 = int(entry1.get())
    num2 = int(entry2.get())

    # 연산에 따라 결과를 계산합니다.
    if operation == "add":
      result = num1 + num2
    elif operation == "subtract":
      result = num1 - num2
    elif operation == "multiply":
      result = num1 * num2
    elif operation == "divide":
      result = num1 / num2  # ZeroDivisionError가 발생할 수 있음

    # 결과를 결과 Entry에 삽입합니다.
    r_entry.delete(0, END)  # 기존 결과를 삭제합니다.
    r_entry.insert(0, str(result))  # 새로운 결과를 삽입합니다.

  except ValueError:
    # 입력값이 정수가 아닐 경우 에러 메시지를 표시합니다.
    r_entry.delete(0, END)
    r_entry.insert(0, "유효한 정수를 입력하세요.")
  except ZeroDivisionError:
    # 0으로 나누기를 시도할 경우 에러 메시지를 표시합니다.
    r_entry.delete(0, END)
    r_entry.insert(0, "0으로 나눌 수 없습니다.")
  except Exception as e:
    # 다른 예외가 발생할 경우 에러 메시지를 표시합니다.
    r_entry.delete(0, END)
    r_entry.insert(0, "오류 발생: " + str(e))


root = Tk()
root.title("사칙연산 계산기")
root.geometry("300x350")

# 1번 정수 입력
label1 = Label(root, text="첫 번째 정수 : ")
label1.pack(pady=10)

entry1 = Entry(root)
entry1.pack(pady=5)

# 2번 정수 입력
label2 = Label(root, text="두 번째 정수 : ")
label2.pack(pady=10)

entry2 = Entry(root)
entry2.pack(pady=5)

# 연산 버튼
add_button = Button(root, text="덧셈", command=lambda: calculate("add"))
add_button.pack(pady=5)

subtract_button = Button(root, text="뺄셈", command=lambda: calculate("subtract"))
subtract_button.pack(pady=5)

multiply_button = Button(root, text="곱셈", command=lambda: calculate("multiply"))
multiply_button.pack(pady=5)

divide_button = Button(root, text="나눗셈", command=lambda: calculate("divide"))
divide_button.pack(pady=5)

# 결과를 표시할 Entry
r_entry = Entry(root)
r_entry.pack(pady=10)

root.mainloop()