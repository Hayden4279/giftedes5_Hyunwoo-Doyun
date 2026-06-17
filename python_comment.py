import matplotlib.pyplot as plt

import numpy as np


# 한글 깨짐 방지 + 음수 정상 출력

plt.rc('font', family='Malgun Gothic') # 그래프 글꼴을 '맑은 고딕'으로 설정

plt.rc('axes', unicode_minus=False) # 음수 기호가 깨지지 않도록 설정



# 1) x 값 생성: 0부터 10까지 100개의 균일한 점 생성

# linspace는 선형 간격으로 숫자를 생성하는 numpy 함수

x = np.linspace(0, 10, 100)



# 2) y 값을 계산: y = x (일차 함수)

y = x



# 3) 그래프 캔버스 생성

# figsize로 그래프 가로/세로 크기 지정 (inch 단위)

plt.figure(figsize=(8, 5))



# 4) 선 그래프 생성

# linewidth로 선 두께 조절

plt.plot(x, y, linewidth=2)



# 5) 제목, 축 레이블, 격자 추가

plt.title("온도")

plt.xlabel("x 값")

plt.ylabel("y 값")

plt.grid(True)



# 6) 그래프 표시

plt.show()